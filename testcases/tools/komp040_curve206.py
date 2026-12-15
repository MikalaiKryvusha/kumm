"""Check the 19 fixed creature species against the original Full records, not the builder."""
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import re
import runpy
import struct
import sys

K=Path(__file__).resolve().parents[2]
O=K.parent/'OblivionRemastered'
world=runpy.run_path(str(O/'tools/pack040/world96.py'))
BASE='47f03cbc3d36e2b14e5017b3176c4a4be50154d2a2379fc1c8c3c008f8a33725'
ANCHORS=dict(AtronachFlame=7,AtronachFrost=13,AtronachStorm=17,BearBlack=7,BearBrown=14,
             Boar=5,Clannfear=11,ClannfearRunt=4,Daedroth=14,DeerBuck=1,DeerDoe=1,
             Goblin1=1,Goblin1Archer=1,MountainLion=10,Rat=1,Scamp=5,ScampStunted=2,
             SpiderDaedra=16,WolfTimber=4)


def plugin(pin):
    folder=O/'_work'/('menu125-'+pin[:12])/'Krinik_Oblivion_Mod_Pack_0_4_0'
    cat=(folder/'catalog.json').read_bytes()
    if hashlib.sha256(cat).hexdigest()!=pin:
        raise ValueError(pin)
    row=json.loads(cat)['artifacts']['full/OblivionRemastered/Content/Dev/ObvData/Data/KrinikOblivionLevelingSystem.esp']
    data=(folder/row['source']).read_bytes()
    if hashlib.sha256(data).hexdigest()!=row['sha256']:
        raise ValueError('digest')
    return data


def expected(role,level,old):
    a=ANCHORS[role]
    fixed=dict(old)
    data=fixed[b'DATA']
    hp=struct.unpack_from('<H',data,6)[0]
    mp,ft=struct.unpack_from('<HH',fixed[b'ACBS'],4)
    def normalized(base,rate):
        def scale(n):
            return 1+Fraction(rate,100)*(n-1)
        return int(base*scale(level)/scale(a))
    skills=tuple(max(0,x+2*(level-a)) for x in data[1:4])
    attack=struct.unpack_from('<H',data,10)[0]
    return (normalized(hp,40),normalized(mp,100),normalized(ft,15),max(1,attack+level-a),*skills)


def inspect(before,after):
    for tag in [b'NPC_',b'LVLC',b'LVLI']:
        if world['index'](before,tag)!=world['index'](after,tag):
            raise ValueError(tag)
    original=world['index'](before,b'CREA')
    current=world['index'](after,b'CREA')
    if original.keys()!=current.keys():
        raise ValueError('Actor IDs')
    prior=world['index'](before,b'SPEL')
    spells=world['index'](after,b'SPEL')
    if not prior.items()<=spells.items():
        raise ValueError('Changed existing abilities')
    for fid,spell in spells.items():
        if world['u32'](dict(spell)[b'SPIT']) != 4:
            raise ValueError(('Not a constant ability',hex(fid)))
        effects=[(tag,v) for tag,v in spell if tag in (b'EFID',b'EFIT')]
        if not effects or len(effects)%2:
            raise ValueError(('Unpaired effects',hex(fid)))
        for i in range(0,len(effects),2):
            if effects[i]!=(b'EFID',b'FOSK') or effects[i+1][0]!=b'EFIT' or effects[i+1][1][:4]!=b'FOSK':
                raise ValueError(('Mismatched effect',hex(fid)))
    seen={}
    for fid,rows in current.items():
        fields=dict(rows)
        role,level=fields[b'EDID'][:-1].decode().removeprefix('KOLSCreature').rsplit('L',1)
        level=int(level)
        old=original[fid]
        if role not in ANCHORS:
            if old!=rows:raise ValueError((role,level))
            continue
        if level==ANCHORS[role] and old!=rows:raise ValueError(('anchor',role))
        def unchanged(items):
            return [(k,v) for k,v in items if k not in (b'DATA',b'ACBS') and
                    not (k==b'SPLO' and world['u32'](v) in spells)]
        if unchanged(rows)!=unchanged(old):raise ValueError(('equipment',role,level))
        d=fields[b'DATA']
        h=fields[b'ACBS']
        src=dict(old)
        if d[:1]+d[4:6]+d[8:10]+d[12:] != (src[b'DATA'][:1]+src[b'DATA'][4:6]+src[b'DATA'][8:10]+src[b'DATA'][12:]):
            raise ValueError(('attributes',role,level))
        if h[:4]+h[8:]!=src[b'ACBS'][:4]+src[b'ACBS'][8:]:
            raise ValueError(('bounds',role,level))
        skills=list(d[1:4])
        for k,v in rows:
            if k!=b'SPLO':continue
            for key,body in spells.get(world['u32'](v),[]):
                if key==b'EFIT':
                    kind,amt,area,duration,target,av=struct.unpack('<4s5I',body)
                    if kind!=b'FOSK' or area or duration or target:raise ValueError('effect')
                    skills[[14,22,31].index(av)]+=amt
        actual=(struct.unpack_from('<H',d,6)[0],*struct.unpack_from('<HH',h,4),struct.unpack_from('<H',d,10)[0],*skills)
        target=expected(role,level,old)
        if actual!=target:raise ValueError((role,level,actual,target))
        seen[role,level]=actual
    if seen.keys()!={(r,n) for r in ANCHORS for n in range(1,125)}:raise ValueError('coverage')
    print(len(seen),'fixed records, 19 unchanged anchors, earlier forms retained')
    for role in sorted(ANCHORS):
        print(role,ANCHORS[role],seen[role,9],seen[role,37])


def live(before,pin):
    root=K/'.work/komp112/curve206'
    if (root/'pin.txt').read_text('ascii').strip()!=pin:
        raise ValueError('Live capture belongs to a different catalogue')
    log=(root/'weather.log').read_text('utf8')
    proof=(root/'final.txt').read_text('utf8')
    levels=re.findall(r'actor (\w+) base (\w+) cell 00005e3d loaded 1 lvl (\d+)',proof)
    if len(levels)!=43 or len({r for r,_,_ in levels})!=43 or 'base 00000007 cell 00005e3d loaded 0 lvl 1 ' not in proof:
        raise ValueError('Check subjects and player level')
    by_id={fid:int(n) for _,fid,n in levels}
    original={f'64{k&0xffffff:06x}':row for k,row in world['index'](before,b'CREA').items()}
    wanted={(role,n) for role in ANCHORS for n in (9,37)}
    wanted.update({('BearBlack',7),('BearBrown',14),('WolfTimber',4),('ScampStunted',115),('Daedroth',124)})
    seen=set()
    pattern=(r' comparison (r\d+l\d+) OK (64[0-9a-f]{6})\n'
             r'[\d:. ]+comparison accept OK \1=(\w+):([0-9,-]+)$')
    for label,fid,obj,raw in re.findall(pattern,log,re.M):
        role,suffix=dict(original[fid])[b'EDID'][:-1].decode().removeprefix('KOLSCreature').rsplit('L',1)
        lvl=int(suffix)
        if by_id[fid]!=lvl or obj in seen or label!=f'r{list(ANCHORS).index(role)}l{lvl}':
            raise ValueError((label,fid,obj))
        hp,mp,ft,_,combat,magic,stealth=expected(role,lvl,original[fid])
        target=[hp,mp,ft]+[combat]*7+[magic]*7+[stealth]*2+[combat]+[stealth]*4
        if list(map(int,raw.split(',')))!=target:
            raise ValueError((role,lvl,raw,target))
        seen.add(obj)
        wanted.remove((role,lvl))
    if wanted:raise ValueError(('missing samples',wanted))
    print(len(seen),'distinct game subjects,',24*len(seen),'observed modified values')


if __name__=='__main__':
    pin=sys.argv[1] if len(sys.argv)>1 else json.loads((Path('D:/Games/Oblivion/Oblivion_Remastered')/'.komp/installation.json').read_bytes())['recipeId']
    inspect(plugin(BASE),plugin(pin))
    live(plugin(BASE),pin)
