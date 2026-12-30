"""Read the native GetQuestRunning predicate only on the inspected shipping executable."""
from pathlib import Path
import hashlib
import mmap
import struct
import sys

EXE = Path(".work/team21/exe/game_1_512_105.exe")
PIN = "bb14a12bc70888904c026126efa143b97411f064e04577157a13c12e4110b8a0"
ROW = 0x8FBA4A0 + 80*56
EXECUTE = 0x6A0D730
EVAL = 0x68CAF90
TG03 = 0x34EA2


def need(ok,reason):
    if not ok:
        raise ValueError(reason)


def predicate(flags):
    need(type(flags) is int and 0 <= flags <= 255,"unknown flags")
    return dict(raw_flags=flags,running=bool(flags & 1),completed=bool(flags & 2))


def verify(read,base):
    """Check the exact descriptor, parameter type, Execute -> Eval edge and both function bodies."""
    def ptr(offset):
        return struct.unpack("<Q",read(base+ROW+offset,8))[0]-base
    need(read(base+ROW+34,2)==b"\1\0" and ptr(0)==0x867B6F8
         and read(base+ptr(0),16)==b"GetQuestRunning\0" and ptr(40)==0x8FB8EC0 and
         read(base+ptr(40)+8,4)==struct.pack("<I",14) and ptr(48)==EXECUTE and ptr(64)==EVAL,
         "unexpected command descriptor")
    execute, test = read(base+EXECUTE,0x73),read(base+EVAL,0x4F)
    need(hashlib.sha256(execute).hexdigest()=="a30ff8a54b136dd07b974f903d8cdd9e0a83b585bcfb18736fa0f2949562d141"
         and hashlib.sha256(test).hexdigest()=="515ec52017f748394cb0204cc079530c76da2cb5e7fd165fc65acee3c5eadf71",
         "changed Execute or Eval")
    need(execute[0x68]==0xE8 and EXECUTE+0x6D+struct.unpack_from("<i",execute,0x69)[0]==EVAL and
         test[0x13:0x17]==bytes.fromhex("f6427801") and
         read(base+0x870FDE0,8)==struct.pack("<d",1.0) and
         read(base+0x86648A8,25)==b"GetQuestRunning >> %0.2f\0", "condition or result changed")


def archive(path=EXE):
    """Read the scratch PE as data. Return only inspected bytes for offline doubles."""
    blocks = {}
    with path.open("rb") as src, mmap.mmap(src.fileno(),0,access=mmap.ACCESS_READ) as data:
        need(hashlib.sha256(data).hexdigest()==PIN,"unknown executable SHA")
        pe = struct.unpack_from("<I",data,0x3c)[0]
        n, size = struct.unpack_from("<H12xH",data,pe+6)
        base = struct.unpack_from("<Q",data,pe+48)[0]
        sections = [struct.unpack_from("<IIII",data,pe+24+size+40*i+8) for i in range(n)]
        def read(addr,length):
            rva = addr-base
            off, = [raw+rva-start for _,start,count,raw in sections
                    if start<=rva and rva+length<=start+count]
            blocks[rva,length] = data[off:off+length]
            return blocks[rva,length]
        verify(read,base)
    return base,blocks


class ReadMismatch(ValueError):
    """Only two complete local samples of the same QUST may reject this way."""


def state(forms, guard, *, exe_sha, quest=TG03):
    """Use a guard bound to this worker and an independently hashed installed executable."""
    need(exe_sha==PIN and type(quest) is int and quest>0, "unsupported executable or quest")
    def sample():
        guard()
        verify(forms.read,forms.base)
        q = forms.form(quest)
        need(q and forms.kind(q)==0x3B and forms.u32(q+16)==quest,"not the requested QUST")
        flags = forms.read(q+0x78,1)
        stage = forms.read(q+0xB8,1)
        need(len(flags)==len(stage)==1 and forms.form(quest)==q,"short or stale quest read")
        return q,dict(quest=f"{quest:08X}",stage=stage[0],source="native Eval equivalent",**predicate(flags[0]))
    first = sample()
    second = sample()
    guard()
    need(first[0]==second[0],"quest pointer changed")
    if first[1]!=second[1]:
        raise ReadMismatch("quest changed during observation")
    return first[1]


def active(row):
    need(row["quest"]=="00034EA2" and row["running"] is True and row["completed"] is False
         and row["stage"] in (0,50), "no active TG03 before activation")


def prepare(forms, process, guard, order, *, exe_sha, location, observe):
    """Return one verified observation. Never start, set, give, move, activate or close."""
    need(process["stand"] in ("A","B") and process["pid"]>0 and
         order[0]=="Oblivion.esm" and order[0x6F]=="LI_EmpireHeart.esp","wrong worker or order")
    case = "B0" if process["stand"]=="A" else "B3"
    quest = state(forms,guard,exe_sha=exe_sha)
    active(quest)
    cell = location(forms)
    need(cell["interior"] and cell["cell"]==(0x35298 if case=="B0" else 0x6F003086),"wrong room")
    row = observe(forms,cell,order,case,"before")
    need(location(forms)==cell and state(forms,guard,exe_sha=exe_sha)==quest,"world drift")
    need((row["case"], row["quest"],row["stage"],row["raw_flags"]) ==
         (case,quest["quest"],quest["stage"],quest["raw_flags"]), "native observation mismatch")
    expected = {"player":[0,1],"B0":[0,0]}
    if case=="B3":
        expected["B3"] = [0,0]
    need(row["columns"]==["000355ED","00008032"] and row["counts"]==expected and
         row["target"]==("000092A3" if case=="B0" else "6F0030BC") and
         row["recipient"]=="000092A3" and row["item"]=="00008032", "wrong recipient or counts")
    guard()
    return dict(case=case,process=process,quest=quest,counts=row["counts"],target=row["target"],
                activation_allowed=False)


def job(cam, forms, process, guard):
    """Pre-action check for an already settled room. Do not select for the fru1 arrival."""
    import importlib.util
    from bound20 import BUILD
    root = Path.cwd()/".work"
    guard()
    need(cam.process==process and cam.live.pid==process["pid"],"wrong private camera")
    raw = (root/BUILD["pack"]/"catalog.json").read_bytes()
    need(hashlib.sha256(raw).hexdigest()==BUILD["catalog"],"catalogue changed")
    import json
    profile, = [v for v in json.loads(raw)["profiles"]
                if (v["id"],v["language"],v["voice"])==("full","ru","SynthVoiceRu")]
    need(BUILD["game_sha"]==json.loads(raw)["executableSha256"]==PIN,"unreviewed game")
    def load(name, path, pin):
        body = path.read_bytes()
        need(hashlib.sha256(body).hexdigest()==pin,"reader changed")
        spec = importlib.util.spec_from_file_location(name,path)
        obj = importlib.util.module_from_spec(spec)
        exec(compile(body,str(path),"exec"),obj.__dict__)
        return obj
    guild = load("guild47",root/"coord47/check.py",
                 "45de8cbbdf9958805c1bb642f55cc943431825a21f5266dbeec5468dfc081629")
    room = load("room47",root/"coord35/quest35/read35.py",
                "bf28fcd282f1addab74123a383af57f504bb8723192673f47432d5bb0628a765")
    return prepare(forms,process,guard,profile["plugins"],exe_sha=BUILD["game_sha"],
                   location=room.location,observe=guild.observe)


if __name__=="__main__":
    need(len(sys.argv)==1,"no live mode")
    base,blocks = archive()
    print("MATCH",PIN,"GetQuestRunning descriptor 56, QUST + 0x78 bit 0, static only")
