"""Run the pinned game routines on mock item, weapon, UI and inventory services."""
import ctypes as ct
from pathlib import Path
import struct
import pefile
from unicorn import Uc, UC_ARCH_X86, UC_MODE_64, UC_HOOK_CODE
from unicorn.x86_const import (UC_X86_REG_RCX as CX, UC_X86_REG_RDX as DX,
    UC_X86_REG_RAX as AX, UC_X86_REG_RSP as SP, UC_X86_REG_R9 as R9)
root=Path(__file__).resolve().parents[2]
work=root/'.work/poison255'
game=Path('D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64')
pe=pefile.PE(str(game/'OblivionRemastered-Win64-Shipping.exe'),fast_load=True)
fixture=ct.CDLL(str(work/'fixture.dll'))
fixture.testCopy.argtypes=[ct.c_void_p]
fixture.testCopy.restype=ct.c_bool
image=ct.create_string_buffer(0x6610000)
ranges=[(0x65f2e70,0x65f31a3),(0x6601ea0,0x6602176)]
for start,end in ranges:
    image[start:end]=pe.get_data(start,end-start)
for start,end in ranges:
    original=image[start]
    image[start]=b'X'
    assert not fixture.testCopy(image)
    image[start]=original
    assert all(image[a:b]==pe.get_data(a,b-a) for a,b in ranges)
assert fixture.testCopy(image) and not fixture.testCopy(image)
assert not hasattr(ct.CDLL(str(work/'KrinikOblivionAutoConfirmPoison.dll')),'testCopy')

def run(kind, mode, patched=True):
    cpu=Uc(UC_ARCH_X86,UC_MODE_64)
    cpu.mem_map(0x10000,0x100000)
    cpu.mem_map(0x6500000,0x200000)
    cpu.mem_map(0x870f000,0x1000)
    cpu.mem_map(0x8f00000,0x600000)
    for addr in [0x19f2b40,0xdfdd50,0xd989c0,0x6bfc4d6,0x676ebf0,0x6bef900]:
        cpu.mem_map(addr&~4095,4096)
    for a,b in ranges:
        cpu.mem_write(a,image[a:b] if patched else pe.get_data(a,b-a))
    def put(addr,value):cpu.mem_write(addr,struct.pack('<Q',value))
    def get(addr):return struct.unpack('<Q',cpu.mem_read(addr,8))[0]
    player,process,weapon,entry,dose=0x20000,0x30000,0x40000,0x50000,0x60000
    put(0x941f708,player)
    put(player+0x138,process)
    put(process,0x31000)
    put(0x31200,0x32000)
    put(entry+0x10,weapon)
    put(weapon+0x118,kind)
    put(player,0x21000)
    put(0x21230,0x22000)
    put(0x100008,0x18000)
    cpu.reg_write(SP,0x100008)
    cpu.reg_write(CX,player)
    cpu.reg_write(DX,dose if mode!='null' else 0)
    events=[]
    def intercept(u,x,size,_):
        if any(a<=x<b for a,b in ranges):return
        result=0
        if x==0x32000:result=0 if mode=='empty' else entry
        elif x==0x6bfc4d6:result=0 if mode=='invalid' else u.reg_read(CX)
        elif x==0x663fac0:result=int(mode=='coated')
        elif x==0x6568d40:events.append('warning')
        elif x==0x6568c40:events.append('prompt')
        elif x==0x6569a70:events.append('normal answer')
        elif x==0x19f2b40:result=0x70000
        elif x==0x6648fe0:
            assert u.reg_read(CX)==entry and u.reg_read(DX)==dose
            events.append('apply')
        elif x==0x22000:
            assert u.reg_read(CX)==player and u.reg_read(DX)==dose and u.reg_read(R9)==1
            events.append('consume one')
        elif x==0x676ebf0:events.append('refresh')
        elif x not in [0xdfdd50,0x655a5a0,0xd989c0,0x656c3e0,0x6bef900]:
            raise AssertionError(hex(x))
        u.reg_write(AX,result)
    # Materialize a RET at each mock service before the first instruction fetch.
    for service in [0x32000,0x6bfc4d6,0x663fac0,0x6568d40,0x6568c40,0x6569a70,0x19f2b40,
                    0x6648fe0,0x22000,0x676ebf0,0xdfdd50,0x655a5a0,0xd989c0,0x656c3e0,0x6bef900]:
        cpu.mem_write(service,b'\xc3')
    cpu.hook_add(UC_HOOK_CODE,intercept)
    if mode=='other':put(player+0x9d0,dose)
    cpu.emu_start(0x6601ea0 if mode=='other' else 0x65f2e70,0x18000,count=850)
    assert cpu.reg_read(SP)==0x100010
    if patched:assert not get(player+0x9d0)
    print(kind,mode,patched,events)
    return events
for kind in (0,5):
    assert run(kind,'normal',False)==['prompt']
    assert run(kind,'normal')==['apply','consume one','refresh']
for kind,mode in [(4,'normal'),(0,'coated'),(0,'empty'),(0,'invalid')]:
    assert run(kind,mode)==run(kind,mode,False)==['warning']
assert run(0,'null')==[]
assert run(0,'other')==['normal answer']

