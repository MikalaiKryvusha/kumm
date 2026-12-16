"""Cross-check eligible source closure before compiling an isolated native catalogue."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import runpy
import struct
import sys

HERE = Path(__file__).resolve().parent
domain = runpy.run_path(str(HERE/"domain.py"))
compiler = runpy.run_path(str(HERE.parent/"actor241/profiles.py"))
require = domain["require"]
WOLVES = {0x6E912,0x1E5F6}


def collect(fid, records, ambiguous, school_lists=frozenset(), *, archers=False):
    """Walk by record signatures independently of the compiler's Slot representation."""
    main = set()
    auxiliary = {b"SCRI":set(), b"ENAM":set(), b"SCIT":set()}
    reasons = set()
    pending=[fid]
    while pending:
        current=pending.pop()
        if current in main:
            continue
        main.add(current)
        require(current in records,"unresolved source")
        tag,rows,mapping=records[current]
        fields=dict(rows)
        if current & 0xFFFFFF in ambiguous:
            reasons.add("ambiguous dependency")
        if tag==b"NPC_":
            reasons.add("NPC class and eligibility")
            continue
        if tag==b"PACK" and b"PTDT" in fields:
            reasons.add("targeted package")
        if tag==b"LVSP" and current not in school_lists and any(
                k==b"LVLO" and v[:2]!=b"\x01\x00" for k,v in rows):
            reasons.add("school threshold")
        if tag==b"AMMO" and not archers:
            reasons.add("ammunition")
        if tag==b"WEAP" and struct.unpack_from("<I",fields[b"DATA"])[0]==4:
            reasons.add("staff")
        if tag==b"SPEL" and struct.unpack_from("<I",fields[b"SPIT"])[0]==4:
            if any(k==b"EFID" and v in (b"FOSP",b"REDG") for k,v in rows):
                reasons.add("resource modifiers")
        for key,value in rows:
            if tag==b"CREA" and key in (b"ZNAM",b"SCRI",b"PKID",b"SNAM",b"SPLO",b"CNTO"):
                offset=0
            elif tag in (b"LVLI",b"LVSP") and key==b"LVLO":
                offset=4
            elif (tag==b"SPEL" and key==b"SCIT") or (
                    tag in (b"BOOK",b"CLOT",b"WEAP",b"ARMO") and key in (b"SCRI",b"ENAM")):
                offset=0
            else:
                continue
            local,=struct.unpack_from("<I",value,offset)
            require(local,"invalid local link")
            target=mapping.resolve(local)
            if tag in (b"CREA",b"LVLI",b"LVSP"):
                pending.append(target)
            else:
                require(target in records,"missing auxiliary")
                if target & 0xFFFFFF in ambiguous:
                    reasons.add("ambiguous dependency")
                auxiliary[key].add((current,target))
    return main,auxiliary,tuple(sorted(reasons))


def digest(records, ids):
    h=sha256()
    for fid in sorted(ids):
        tag,rows,mapping=records[fid]
        h.update(struct.pack("<I",fid)+tag)
        for k,v in rows:
            h.update(k+struct.pack("<I",len(v))+v)
        h.update(struct.pack("<I",len(mapping)))
        for m in mapping:
            h.update(struct.pack("<I",m))
    return h.hexdigest()


def select(records,bad,originals,school_lists=frozenset(),*,archers=False,
           expected=domain["PIN"],without_flags=frozenset()):
    points,roots,_=domain["graph"](records,bad,expected=expected,without_flags=without_flags)
    members=set.union(set(),*roots.values())
    pins,excluded,levels={},{},{}
    refs={b"SCRI":set(),b"ENAM":set(),b"SCIT":set()}
    for fid in sorted(members | WOLVES):
        ids,auxiliaries,reasons=collect(fid,records,bad,school_lists,archers=archers)
        if reasons:
            excluded[fid]=reasons
            continue
        pins[fid]=digest(records,ids)
        levels[fid]=domain["anchor"](fid,records,originals)
        for tag,pairs in auxiliaries.items():
            refs[tag].update(pairs)
    links={}
    for tag,pairs in refs.items():
        h=sha256()
        for owner,fid in sorted(pairs):
            h.update(struct.pack("<II",owner,fid))
            for k,v in records[fid][1]:
                h.update(k+struct.pack("<I",len(v))+v)
            for m in records[fid][2]:
                h.update(struct.pack("<I",m))
        links[tag]=h.hexdigest()
    signature=sha256(repr((pins,excluded,levels,links)).encode("ascii")).hexdigest()
    return signature,pins,excluded,levels,links

SOURCE = "b567a56767dfb0f09f6cf8cd006826232151aedf85423d50ecae6cbf4a6c9cd3"


def checked(records,bad,originals,*,manifest=SOURCE,school_lists=frozenset(),archers=False):
    signature,pins,excluded,levels,links=select(records,bad,originals,school_lists,archers=archers)
    require(signature==manifest,"profile source manifest")
    require(compiler["PINS"].items()<=pins.items(),"regression")
    tables=compiler["compile_profiles"](records,bad,pins=pins,anchors=levels,links=links,
                                        school_lists=school_lists,archers=archers)
    return tables,excluded


def captures(records,bad,*,high=False):
    result=[]
    points,roots,_=domain["graph"](records,bad)
    journals=[
        (239,11784,"03b4cd5aa05e9695f08a9df018af9bbbfa75e2d7d24a0f20ef7559d105cd1701"),
        (240,35624,"e3cb7163ed053b43b0a46445516ac97446073fbc064674f457a2c4de57c58b1d"),
        (251,31232,"593a287431b7dd2bc58081fbef4e11110fb857b22960c3262a583923cd1d5d62")]
    if high:
        journals.append((262,35764,"590206a7d8a1fbf5fbb21807c90ac7bba7cbee598c7ff59bb97fe0386a53a495"))
    for case,pid,digest in journals:
        domain["captured"](case,pid,digest,points,roots)
        path=domain["JOURNALS"]/f"actor{case}"/f"events_{pid}.bin"
        data=path.read_bytes()
        require(sha256(data).hexdigest()==digest,"capture changed")
        count,=struct.unpack_from("<I",data)
        seen={}
        members=0
        for _,_,stage,point,species,amount,status in struct.iter_unpack("<Q6I",data[16:16+count*32]):
            require(status==1 and stage<90,"trace loss")
            if stage==58:
                seen.setdefault(point,[]).append((species,amount))
                members+=amount
        require(len(seen)==24 and members=={239:28,240:29,251:29,262:31}[case],"unexpected roster")
        result.extend((case,p,points[p],rows) for p,rows in seen.items())
    return result


if __name__=="__main__":
    records,bad,originals=domain["read"]()
    tables,excluded=checked(records,bad,originals)
    print("catalogue",*(len(table) for table in tables))
    print("excluded",Counter(excluded.values()))
    print("excluded IDs",*[f"{fid:08X}" for fid in excluded])
    for fid,field,label in [(0x1E5EA,b"DATA","profile source manifest"),
                            (0x5D2BA,b"LVLF","profile source manifest"),
                            (0xC768B,b"SCDA","profile source manifest")]:
        tag,rows,mapping=records[fid]
        changed=[(k,v[:-1]+bytes([v[-1]^1]) if k==field else v) for k,v in rows]
        try:
            checked({**records,fid:(tag,changed,mapping)},bad,originals)
        except ValueError as exc:
            require(exc.args[0]==label,exc)
        else:
            raise ValueError(("unnoticed source change",fid))
    for fid in (0x1E5EA,0x84B1C):
        tag,rows,mapping=originals[fid]
        for field in (b"EDID",b"ACBS"):
            changed=[(k,(b"Other" if field==b"EDID" else v[:10]+bytes(2)+v[12:]) if k==field else v)
                     for k,v in rows]
            try:
                domain["anchor"](fid,records,{fid:(tag,changed,mapping)})
            except ValueError as exc:
                require(exc.args[0]==("species changed" if field==b"EDID" else "no fixed anchor"),exc)
            else:
                raise ValueError(("invalid original",fid,field))
    print("3 changed sources and 4 contradictory originals rejected")
    emit=compiler["emit"]
    path=Path(sys.argv[1])
    path.parent.mkdir(parents=True,exist_ok=True)
    saved=captures(records,bad)
    path.write_text("namespace komp::birth { const Catalogue& compiledProfiles(){\n"
                    "static const Catalogue data{\n"+",\n".join(emit(t.items()) for t in tables)
                    +"};\nreturn data;\n}}\n","ascii")
    path.with_name("captures.inc").write_text("const std::vector<Capture> captures="+emit(saved)+";\n","ascii")
