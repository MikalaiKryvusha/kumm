"""Read the actual Full gate scripts. Interpret the changed TES4 instructions, not their SCTX comments."""
from pathlib import Path
import runpy
import struct
import json
from collections import defaultdict

root=Path(__file__).resolve().parents[3]/"OblivionRemastered"
W=runpy.run_path(str(root/"tools/pack040/world96.py"))
u32=W["u32"]
def u16(b,i=0): return struct.unpack_from("<H",b,i)[0]
def bundle(label,lang):
    c=next((root/"_work"/label).glob("*/catalog.json"))
    cat=json.loads(c.read_bytes())
    profile=next(p for p in cat["profiles"] if p['id']=='full' and p['language']==lang)
    def get(n):
        k,=[i for i in profile["artifacts"] if cat["artifacts"][i]["path"].endswith('/'+n)]
        return (c.parent/cat["artifacts"][k]["source"]).read_bytes()
    return get

def block(code,offset):
    assert u16(code,offset)==0x10
    start=offset+4+u16(code,offset+2)
    stop=start+u32(code,offset+6)
    assert code[stop-4:stop]==b"\x11\0\0\0"
    return code[start:stop],stop

def instructions(b):
    pos=0
    ops=[]
    while pos<len(b):
        tag=u16(b,pos)
        if tag==0x1c:
            # Reference 1 is the marker of the gate itself, a higher number names one of the starting markers and may only be switched on.
            owner,op=u16(b,pos+2),{0x1021:"enable",0x1022:"disable"}[u16(b,pos+4)]
            assert b[pos+6:pos+8]==bytes(2) and (owner==1 or op=="enable")
            ops.append((op,b"") if owner==1 else ("seed",owner))
            pos+=8
            continue
        length=u16(b,pos+2)
        ops.append((tag,b[pos+4:pos+4+length]))
        pos+=4+length
    assert pos==len(b)
    for i,(tag,arg) in enumerate(ops):
        if tag==0x16:
            assert u16(arg,2)==len(arg)-4 and ops[i+1+u16(arg)][0]==0x19,(i,tag,arg)
    return ops

class State:
    def __init__(self,story=100):
        self.mq=defaultdict(int,{17:90,18:90,19:50,22:1})
        self.globals={7:5,8:23.75,9:0}
        self.story=story
        self.kvatch=100
        self.disabled=True
        self.destroyed=False
        self.rolled=0
        self.n=0
        self.forced=0
        self.local=defaultdict(int)
        self.draws=0
        self.forming=0
        self.resets=0
        self.off=0
        self.elapsed=0.25
        self.distance=9000  # of the hero, on foot a site loads two cells away
        self.stage_refs={2: "story"}
        self.seeded,self.own=[],None  # the starting markers switched on, and the number of the one this gate hangs on

    def expression(self,b,ctrl):
        args=b[1:].split(b' ')
        stack=[]
        for t in args:
            if t.startswith(b'X'):
                cmd=u16(t,1)
                if cmd==0x103a:
                    assert u16(t,3)==5 and t[5:8]==b'\x01\x00r'
                    ref=u16(t,8)
                    if ctrl:
                        assert ref in (1,3)
                        v=self.kvatch if ref==1 else self.story
                    else:
                        assert ref in self.stage_refs
                        v=getattr(self,self.stage_refs[ref])
                elif cmd==0x1023:v=int(self.disabled)
                elif cmd==0x100c:v=self.elapsed
                elif cmd==0x1001:v=self.distance
                elif cmd==0x10cb:v=int(self.destroyed)
                elif cmd==0x104d:
                    self.draws+=1
                    v=self.rolled
                elif cmd==0x1113:v=0xabcd
                else:raise AssertionError(t)
            elif t.startswith(b'r'):
                assert u16(t,1)==(2 if ctrl else 3) and t[3:4]==b's'
                v=self.mq[u16(t,4)]
            elif t.startswith(b'G'):v=self.globals[u16(t,1)]
            elif t.startswith((b's',b'f')):v=self.local[u16(t,1)]
            elif t.isdigit():v=int(t)
            else:
                y,x=stack.pop(),stack.pop()
                v={b'==':x==y,b'!=':x!=y,b'<':x<y,b'<=':x<=y,b'>':x>y,b'>=':x>=y,
                   b'+':x+y,b'-':x-y,b'&&':bool(x and y),b'||':bool(x or y)}[t]
            stack.append(v)
        assert len(stack)==1
        return stack[0]

    def run(self,ops,ctrl=False):
        i=0
        while i<len(ops):
            tag,arg=ops[i]
            i+=1
            if tag in (0x11,0x1e):return
            if tag==0x16:
                if not self.expression(arg[4:],ctrl):i+=u16(arg)
            elif tag==0x15:
                if arg[:1]==b'r':
                    assert u16(arg,1)==(2 if ctrl else 3)
                    dest,idx,n=self.mq,u16(arg,4),6
                else:
                    dest,idx,n=self.globals if arg[:1]==b'G' else self.local,u16(arg,1),3
                assert len(arg)==n+2+u16(arg,n)
                dest[idx]=self.expression(arg[n+2:],ctrl)
            elif tag=="enable":
                assert self.local[3]==0xabcd
                self.disabled=False
                self.n+=1
            elif tag=="seed":
                self.seeded.append(arg)
                if arg==self.own:
                    self.disabled=False
            elif tag=="disable":
                assert self.local[3]==0xabcd and self.local[12]>0
                assert not self.destroyed and not self.local[6]
                self.disabled=True
                self.off+=1
            elif tag==0x1165:
                self.forced+=1
                self.destroyed=True
            elif tag==0x10cc:
                assert arg==bytes.fromhex("01006e00000000")
                self.destroyed=False
            elif tag==0x1146:
                # Reset only the newly live door after clearing both flags.
                assert not arg and not self.disabled and not self.destroyed and not self.local[6]
                self.resets+=1
            elif tag==0x1013:
                # Only the stock PlayGroup Equip 1 form is valid here.
                assert arg==bytes.fromhex("020011006e01000000")
                assert not self.destroyed and not self.disabled
                self.forming+=1
            elif tag not in (0x19,0x112a,0x112b,0x1059):
                raise AssertionError(tag)

def cases(load,closing,control):
    s=State(99)
    s.kvatch=0
    s.mq[18]=25
    s.run(control,True)
    assert s.mq[18]==25
    s.kvatch=100
    s.run(control,True)
    assert s.mq[18]==90 and s.mq[19]==50
    s.mq[17]=89
    s.rolled=50
    s.run(load)
    assert s.n==1 and s.mq[17]==90 and s.local[10]==1
    s.destroyed=True
    s.run(closing)
    s.run(closing)
    assert s.mq[17]==89 and s.mq[20]==1
    s.story=100
    s.run(control,True)
    assert [s.mq[k] for k in (18,19,22)]==[30,10,1]
    for count in (0,29,30):
        wins=[]
        for roll in range(100):
            s=State()
            s.globals[9]=count
            s.rolled=roll
            s.run(load)
            assert s.draws==int(count<30)
            assert s.mq[18]==30 and s.mq[19]==10
            assert s.globals[9]==s.mq[17]==count+s.n
            if s.n:wins.append(roll)
        assert wins==(list(range(10)) if count<30 else [])
    legacy=State()
    legacy.disabled=False
    legacy.run(load)
    assert legacy.forced==1 and not legacy.n
    legacy.run(load)
    assert legacy.local[11]==1 and legacy.mq[20]==1 and not legacy.draws
    for use_load in (True,False):
        s=State()
        s.run(load)
        assert s.local[10]==2 and s.n==1
        s.run(load)
        assert not s.forced and s.draws==1
        s.destroyed=True
        s.run(load if use_load else closing)
        s.run(closing)
        assert s.globals[9]==0 and s.mq[17]==0 and s.mq[20]==1 and s.local[10]==0
        for day,hour in [(4,12),(6,0),(12,23.74)]:
            s.globals.update({7:day,8:hour})
            s.run(load)
            assert s.n==1 and s.draws==1
        s.globals[8]=23.75
        s.run(load)
        assert s.n==2 and s.globals[9]==1 and s.local[10]==2 and not s.destroyed
        s.destroyed=True
        s.run(closing)
        assert s.mq[20]==2 and s.globals[9]==0
    s=State()
    s.destroyed=True
    s.local[10]=2
    s.globals[7]=0
    s.run(closing)
    s.run(load)
    assert not s.n and s.globals[9]==0
    fresh=State()
    fresh.globals=s.globals
    fresh.run(load)
    assert fresh.n==1 and s.globals[9]==1
    s.run(load)
    assert s.n==0 and s.globals[9]==1

def verify(lang, trial="review106"):
    get=bundle(trial,lang)
    prior=bundle("npc_shrine_lived",lang)
    def script(blob,fid):
        rows=W['index'](blob,b'SCPT')[fid]
        d=dict(rows)
        code=d[b'SCDA']
        refs=[u32(v) for t,v in rows if t in (b'SCRO',b'SCRV')]
        assert u32(d[b'SCHR'],8)==len(code) and u32(d[b'SCHR'],4)==len(refs)
        return code,refs
    raw=get("KrinikRandomGateCooldown.esp")
    counter=W['index'](raw,b'GLOB')
    assert set(counter)=={0x1000800} and dict(counter[0x1000800])[b'FLTV']==bytes(4)
    code,refs=script(raw,0x84b06)
    assert refs==[3,0x2a38f,0x1e722,0x14,0x836d5,0x3ecf1,0x39,0x38,0x1000800]
    old,_=script(prior("KrinikRandomGateCooldown.esp"),0x84b06)
    loading,end=block(code,4)
    activate,end=block(code,end)
    game,end=block(code,end)
    assert len(code)==end
    prev,offset=block(old,4)
    was,offset=block(old,offset)
    tail,_=block(old,offset)
    ignore=bytes.fromhex("16000d000200090020730700")
    assert activate==was
    # The archived NPC trial predates the fix moving the destroyed guard ahead of ignore.
    # Excise its old closure at its original position, then compare every remaining byte.
    old_close=tail.index(bytes.fromhex("16001b00040017002058cb10"))
    original_weather=tail.index(bytes.fromhex("16001d001a00190020582310"),old_close)
    assert tail.startswith(ignore) and original_weather-old_close==95
    assert game[game.index(ignore):]==tail[:old_close]+tail[original_weather:]
    assert loading[:47]==prev[:47]
    control,refs=script(get("MaxOblivionGates.esp"),0x0c00234f)
    assert refs==[0x1e725,0x1e722,0x2a38f]
    commands,end=block(control,4)
    assert len(control)==end
    assert get("Patch-UORP-MaxOblivionGates-Standalone.esp")==prior("Patch-UORP-MaxOblivionGates-Standalone.esp")
    cases(instructions(loading),instructions(game[:game.index(ignore)]),instructions(commands))
    print(lang,"PASS: 300 rolls, stage 99/100, 30 cap, 7 days, fresh site, force-close and two reopen cycles")

if __name__=="__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--trial", choices=("review106", "inventory116"), default="review106")
    args = parser.parse_args()
    if not __debug__: raise SystemExit("Assertions required")
    for lang in ("ru","en"):verify(lang, args.trial)
