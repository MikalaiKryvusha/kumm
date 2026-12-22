"""Static reader: vtable slots and disassembly of the installed executable. Read only."""
import bisect, struct, sys
from pathlib import Path
import pefile, capstone
EXE=Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe")
LIB=EXE.parent/"OBSE/Plugins/versionlib-1-512-105-0.bin"
pe=pefile.PE(str(EXE),fast_load=True)
base=pe.OPTIONAL_HEADER.ImageBase
sec=next(s for s in pe.sections if s.Name.startswith(b".pdata"))
raw=sec.get_data()
rows=sorted(t for t in struct.iter_unpack("<III",raw[:len(raw)//12*12]) if t[0])
starts=[r[0] for r in rows]
def func(rva):
    """Chained unwind fragments: return the fragment that holds rva."""
    i=bisect.bisect_right(starts,rva)-1
    return rows[i] if i>=0 and rows[i][0]<=rva<rows[i][1] else None
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_64)
md.detail=True
def dis(rva,end=None,limit=400):
    f=func(rva)
    end=end or (f[1] if f else rva+64)
    for n,i in enumerate(md.disasm(pe.get_data(rva,end-rva),rva)):
        if n>=limit: print("..."); break
        extra=""
        if i.mnemonic in("call","jmp") and i.op_str.startswith("0x"): extra=""
        elif "rip" in i.op_str:
            off=i.disp
            extra=f" ; ={i.address+i.size+off:X}"
        print(f"{i.address:X}: {i.mnemonic} {i.op_str}{extra}")
def vt(ident,slots):
    t,=struct.unpack_from("<I",LIB.read_bytes(),96+4*ident)
    for s in slots:
        p,=struct.unpack("<Q",pe.get_data(t+8*s,8))
        print(f"id {ident} table {t:X} slot {s:X} -> {p-base:X}")
if __name__=="__main__":
    for a in sys.argv[1:]:
        if a.startswith("vt:"):
            i,s=a[3:].split(":"); vt(int(i),[int(x,16) for x in s.split(",")])
        else:
            r,_,e=a.partition("-"); print("==",a,[hex(x) for x in func(int(r,16)) or ()]); dis(int(r,16),int(e,16) if e else None)
