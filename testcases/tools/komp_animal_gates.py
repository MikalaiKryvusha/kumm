"""Positive smoke of the two localized Full outputs. Read the actual compiled scripts."""
from pathlib import Path
import runpy
import struct

smoke=runpy.run_path(str(Path(__file__).with_name("komp_npc_manager.py")))
W=smoke["W"]
u16=lambda raw,i:int.from_bytes(raw[i:i+2],"little")


def records(blob,kind):
    return W["index"](blob,kind)


def instructions(body):
    pos=0
    while pos<len(body):
        opcode,size=struct.unpack_from("<HH",body,pos)
        assert pos+4+size<=len(body)
        yield pos,opcode,body[pos+4:pos+4+size]
        pos+=4+size


def check_script(rows):
    by=dict(rows)
    code=by[b"SCDA"]
    assert struct.unpack("<5I",by[b"SCHR"])==(0,3,len(code),11,0)
    assert [W["u32"](v) for t,v in rows if t==b"SCRO"]==[20,57,56]
    inst=list(instructions(code))
    for j,(pos,op,payload) in enumerate(inst):
        assert op not in (0x1016,0x100F)  # No StartCombat or SetActorValue.
        if op==0x16:
            assert inst[j+1+u16(payload,0)][1]==0x19
            assert u16(payload,2)==len(payload)-4
        if op==0x10:
            end=next(p for p,verb,v in inst[j+1:] if verb==0x11)
            assert end+4==pos+4+len(payload)+W["u32"](payload,2)
    assert b" G\x02\0" in code and b" G\x03\0" in code
    assert b" 86400 *" in code and b" 3600 *" in code
    assert b"GetCurrentTime" not in by[b"SCTX"]


def check_gate(rows):
    d=dict(rows)
    code=d[b"SCDA"]
    assert struct.unpack("<5I",d[b"SCHR"])==(0,8,len(code),9,0)
    assert [W["u32"](v) for k,v in rows if k==b"SCRO"][-2:]==[0x39,0x38]
    start=code.index(b" s\x06\0 1 == f\x08\0 0 > &&")
    raw=code[start:start+u16(code,start-2)]
    assert code[start-8:start-6]==b"\x16\x00" and u16(code,start-4)==1
    assert code[start+len(raw):][:8]==bytes.fromhex("1e00000019000000")
    assert code[14+W["u32"](code,10):][:6]==bytes.fromhex("100008000200")
    for slot,ref in [(8,7),(9,8)]:
        assert struct.pack("<HHcHH",21,9,b"f",slot,4)+b" G"+struct.pack("<H",ref) in code

    def blocked(day,hour,closed=5):
        operands={b"s\x06\0":1,b"f\x08\0":closed,b"f\x09\0":23.75,b"G\x07\0":day,b"G\x08\0":hour}
        ops={b"-":lambda a,b:a-b,b"==":lambda a,b:a==b,b">":lambda a,b:a>b,
             b"<":lambda a,b:a<b,b"&&":lambda a,b:a and b,b"||":lambda a,b:a or b}
        stack=[]
        for token in raw.strip(b" ").split(b" "):
            if token in ops:
                b,a=stack.pop(),stack.pop()
                stack.append(ops[token](a,b))
            else:
                stack.append(operands[token] if token in operands else int(token))
        assert len(stack)==1
        return stack[0]
    assert blocked(6,0) and blocked(12,23.74)
    assert not blocked(12,23.75) and not blocked(13,0) and not blocked(6,0,0)


for lang in ("ru","en"):
    cat,order,get=smoke["bundle"]("npc_shrine_lived",lang)
    blob=get("KrinikOblivionNPCManagerAnimals.esp")
    base=records(get("ORWOUnleveled.esp"),b"CREA")
    animals=records(blob,b"CREA")
    scripts=records(blob,b"SCPT")
    assert len(animals)==10 and len(scripts)==2
    for i,r in animals.items():
        assert [(k,v) for k,v in r if k!=b"SCRI"]==base[i]
        assert W["u32"](dict(r)[b"SCRI"]) in scripts
    for r in scripts.values():
        check_script(r)
    check_gate(records(get("KrinikRandomGateCooldown.esp"),b"SCPT")[0x84b06])
    assert order.index("MaxOblivionGates.esp")<order.index("Patch-UORP-MaxOblivionGates-Standalone.esp")
    assert order.index("ORWOUnleveled.esp")<order.index("KrinikOblivionNPCManagerAnimals.esp")
    print(lang,"10 baseline records, 2 scripts, per-gate cooldown and masters OK")
