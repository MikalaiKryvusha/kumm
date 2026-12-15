"""Run the actual game-side Lua formulas against independent arithmetic through the signed 16-bit boundary."""
from pathlib import Path
import runpy
import struct
import subprocess

K=Path(__file__).resolve().parents[2]
G=K.parent/'OblivionRemastered/github/mods/KrinikOblivionLevelingSystem'
old=runpy.run_path(str(Path(__file__).with_name('komp040_curve206.py')))
W=old["world"]
BASE=old["plugin"](old["BASE"])
original=W['index'](BASE,b'CREA')
anchors=old["ANCHORS"]
fact={}
for fid, rows in original.items():
    record=dict(rows)
    name=record[b'EDID'][:-1].decode().removeprefix('KOLSCreature')
    if not name.endswith('L1'): continue
    role=name[:-2]
    data=record[b'DATA']
    hp=struct.unpack_from('<H',data,6)[0]
    mp,ft=struct.unpack_from('<HH',record[b'ACBS'],4)
    fact[role]=(anchors.get(role,1),hp,mp,ft,*data[1:4],int(role not in anchors))
if len(fact)!=24:raise ValueError('incomplete source')
fact['synthetic']=(31,700,17,51,60,55,34,0)
fact['fragile']=(31,1,0,100,25,5,25,0)

LUA="""
local m=dofile('growth.lua')
local fragile={anchor=31,health=1,magicka=0,fatigue=100,combat=25,magic=5,stealth=25}
assert(m.creature(fragile,31,0).health==1, "a living creature spawned dead")
for _,pair in ipairs({{0,99},{32768,80},{1,-1},{1,100},{1,1.5},{'1e40',78},{-1,40},{1.0,99}}) do
    assert(not pcall(m.level,table.unpack(pair)))
end
for line in io.lines() do
    local h,face,a,hp,mp,ft,c,mag,ste,auto=line:match('^(%d+) (%d+) (%d+) (%d+) (%d+) (%d+) (%d+) (%d+) (%d+) (%d+)$')
    local r={anchor=tonumber(a),health=tonumber(hp),magicka=tonumber(mp),fatigue=tonumber(ft),
             combat=tonumber(c),magic=tonumber(mag),stealth=tonumber(ste),automatic=auto=='1'}
    local v=m.creature(r,tonumber(h),tonumber(face))
    print(table.concat({v.level,v.health,v.magicka,v.fatigue,v.combat,v.magic,v.stealth},' '))
end
"""
def oracle(role,parent,face):
    level=min(32767,max(1,-(-parent*face//80)))
    a,hp,mp,ft,c,m,s,auto=fact[role]
    delta=level if auto else level-a
    return (level,max(1,hp*(2*level+3)//(2*a+3)),mp*level//a,ft*(3*level+17)//(3*a+17),
            *(max(0,x+2*delta) for x in (c,m,s)))


def test():
    parents=(1,9,37,99,100,101,124,125,255,256,300,301,372,500,1000,8192,
             16383,16384,26477,26478,26479,32766,32767)
    cases=[(r,p,f) for r in fact for p in parents for f in range(100)]
    cases.extend((r,n,80) for r in fact for n in range(1,125))
    inputs=''.join(' '.join(map(str,(p,f,*fact[r])))+'\n' for r,p,f in cases)
    run=subprocess.run(['lua','-e',LUA],input=inputs,text=True,cwd=G,capture_output=True)
    if run.returncode:raise ValueError(run.stderr)
    for case,line in zip(cases,run.stdout.splitlines(),strict=True):
        want=' '.join(map(str,oracle(*case)))
        if line!=want:raise ValueError((case,line,want))
    for p in (300,26478,26479,32767):
        print(p,oracle('Wolf',p,99))
    print('passed',len(cases),'births using',len(fact),'parameter sets')


if __name__=='__main__':test()
