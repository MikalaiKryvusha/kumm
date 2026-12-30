"""Read the pinned 0.6.0 d20 plugin set without attaching to a game.
Private inputs: coordinator 45's readers and stock copies. No modification of a pack.
"""
from pathlib import Path
import collections, json, math, mmap, re, struct, sys, zlib
from functools import lru_cache

ROOT=Path.cwd()
W=ROOT/'.work'
sys.path.insert(0,str(W/'coord45/npc45/release'))
import audit as a
import agni326 as ag
pf=a.pf
PACK=W/'komp051/d20'
PIN='db5d91377e27c16f8265782e8609668e6c3c73daacceb7511b25dcbc67287bcb'
STOCK=W/'team21/stock'
REPORT=W/'coord48'
REPORT.mkdir(exist_ok=True)
MOD={s+'.esp':n for n,group in a.UNITS.items() for s in group}
cat,pin=a.read_catalog(PACK)
a.need(pin==PIN and sys.flags.isolated and __debug__ and sys.flags.dont_write_bytecode,'wrong input or flags')
read=a.checked_reader(PACK)
U=a.num

def label(k):
    return '%s:%06X'%k if k else 'null'

def resolve(orders,n):
    if n==0:return None
    return (orders[min(n>>24,len(orders)-1)],n&0xffffff)

# TES4 field definitions and CTDA parameter table from wbDefinitionsTES4.pas.
# Never interpret arbitrary four-byte values in floating-point, text or compiled code.
SIMPLE=set('NAME XOWN XMRC XTRG XESP SCRI SCRO QSTI QSTA TCLT ZNAM INAM CSCR CSDI PKID SPLO XCCM CNTO XTEL BTXT ATXT QNAM SCIT'.split())
BY_TYPE={'NPC_':'RNAM CNAM HNAM ENAM SNAM','CREA':'SNAM','RACE':'SPLO',
         'CONT':'SNAM','DOOR':'SNAM ANAM','ARMO':'ENAM','WEAP':'ENAM',
         'INFO':'PNAM','WRLD':'CNAM WNAM'}
def refs(kind,t,v):
    if t in SIMPLE or t in BY_TYPE.get(kind,'').split():yield U(v)
    elif t=='LVLO' or t=='XLOC':yield U(v,4)
    elif t=='XCLR' or kind=='RACE' and t in ('HNAM','ENAM'):
        for i in range(0,len(v),4):yield U(v,i)
    elif kind=='RACE' and t in ('CNAM','DNAM','VNAM'):
        if len(v)==8: yield from struct.unpack('<II',v)
    elif t=='PLDT' and U(v) in (0,1,4) or t=='PTDT' and U(v) in (0,1):yield U(v,4)
    elif t=='CTDA':
        op=U(v,8)
        a.need(op in (1,32,47,53,56,58,62,67,72,84,161),'unknown condition '+str(op))
        if v[0]&4:yield U(v,4)
        if op!=62: yield U(v,12)

def records(data,masters):
    # CELL children group 6 retains the real space even across nested subgroups.
    def walk(at,end,cell=None):
        while at<end:
            tag,size,flags,key,_=pf.HEAD.unpack_from(data,at)
            stop=at+size+(0 if tag==b'GRUP' else 20)
            a.need(at+20<=stop<=end,'bad group range')
            if tag==b'GRUP':
                yield from walk(at+20,stop,resolve(masters,flags) if key==6 else cell)
            elif tag!=b'TES4':
                yield resolve(masters,key),tag.decode('ascii'),flags,at+20,stop,cell
            at=stop
    yield from walk(0,len(data))

def unpack(data,start,end,flags):
    body=data[start:end]
    if flags&pf.COMPRESSED:
        raw=zlib.decompress(body[4:])
        a.need(len(raw)==U(body),'compression')
        return raw
    return body

def plugin(name,files):
    item=files.get(a.DATA+name)
    if item:return read(item)
    path=STOCK/name
    with path.open('rb') as f:return mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)

# Shared masters are scanned once across languages. Keep winning type for every record,
# bodies only where needed for the checks, and cell ownership for all placed objects.
@lru_cache(None)
def scan(name,sha):
    data=plugin(name,active)
    masters=pf.masters(data,name)
    ids={}
    kept={}
    for key,kind,flags,start,end,cell in records(data,masters):
        if not key:continue
        ids[key]=kind if not flags&32 else 'deleted'
        if name in MOD or kind in ('QUST','KEYM') or kind in ('REFR','ACHR','ACRE','CONT','NPC_','CREA','LVLI','SCPT','INFO'):
            body=unpack(data,start,end,flags)
            if name in MOD or kind in ('QUST','KEYM'):
                pairs=[(tag.decode(),v) for tag,v,_ in pf.fields(body)]
            else:
                pairs=[(tag.decode(),v) for tag,v,_ in pf.fields(body) if tag in (b'CNTO',b'NAME',b'LVLO',b'SCTX')]
            if pairs:kept[key]=(kind,pairs,cell,flags)
    if isinstance(data,mmap.mmap):data.close()
    return masters,ids,kept

def first(fields,t,default=b''):
    return next((v for k,v in fields if k==t),default)

def resolved(types,target):
    return types.get(target) not in (None,'deleted')

def translated(tables,text):
    return bool(tables['ST_LogEntries'].get(text,'').strip())

def stage_check(quests,name,num):
    return name.lower() in quests and num in quests[name.lower()]

def pair(doors,start):
    return start in doors and doors.get(doors[start])==start

def close_pairs(objects):
    grid=collections.defaultdict(list)
    for k,(space,tag,point) in objects.items():
        bucket=(space,*(int(math.floor(v/40)) for v in point))
        grid[bucket].append(k)
    for k,(space,tag,pt) in objects.items():
        if tag not in ('CONT','DOOR','NPC_','CREA'):continue
        x,y,z=(int(math.floor(v/40)) for v in pt)
        for i in (x-1,x,x+1):
            for j in (y-1,y,y+1):
                for h in (z-1,z,z+1):
                    for other in grid.get((space,i,j,h),()):
                        if other==k:continue
                        _,kind,q=objects[other]
                        if kind not in ('CONT','DOOR','NPC_','CREA','STAT','FURN','ACTI'):continue
                        if kind in ('CONT','DOOR','NPC_','CREA') and k>other:continue
                        d=math.dist(pt,q)
                        if d<40:yield label(k),tag,label(other),kind,round(d,2)

def valid_list(values):
    if not values:return False
    # A null can be eligible only if it survives the level filter.
    flags=first(values,'LVLF',b'\0')[0]
    rows=[(int.from_bytes(v[:2],'little'),U(v,4)) for t,v in values if t=='LVLO']
    if not rows:return False
    for level in {1,*[n for n,_ in rows if n>0]}:
        eligible=[r for r in rows if r[0]<=level]
        if eligible and not flags&1:
            high=max(t for t,_ in eligible)
            eligible=[r for r in eligible if r[0]==high]
        if any(not x for _,x in eligible):return False
    return True

def key_ok(key,types,holders):
    return types.get(key)=='KEYM' and bool(holders.get(key))

def controls():
    k=('a',3)
    assert not resolved({},k) and not resolved({k:'deleted'},k) and resolved({k:'REFR'},k)
    assert not translated({'ST_LogEntries':{'key':'  '}},'key')
    assert not translated({'ST_LogEntries':{}},'key') and translated({'ST_LogEntries':{'key':'entry'}},'key')
    assert not pair({1:2,2:3},1) and pair({1:2,2:1},1)
    assert not key_ok(k,{k:'KEYM'},{}) and not key_ok(k,{k:'MISC'},{k:[1]}) and key_ok(k,{k:'KEYM'},{k:[1]})
    assert not stage_check({'q':{50}},'q',100) and stage_check({'q':{50}},'q',50)
    null=('LVLO',struct.pack('<H2xIH2x',0,0,1))
    row=('LVLO',struct.pack('<H2xIH2x',1,12,1))
    assert not valid_list([]) and not valid_list([null]) and valid_list([null,row])
    assert not valid_list([null,row,('LVLF',b'\1')])
    assert not list(close_pairs({k:(1,'CONT',(0,0,0)),('b',1):(2,'STAT',(0,0,0))}))
    # D19 and d20 differ only in the chest translation. Use physical reference origins.
    for build,expected in [('d19',True),('d20',False)]:
        path=W/'komp051'/build
        c,h=a.read_catalog(path)
        a.need(h==({'d19':"c233b69b7ffeaddb37c66d0dfadd29448fde06adb5175a0b8a89eae331ef1288",'d20':PIN}[build]),'bad build')
        f=a.mapping(c,a.profiles(c)['full','ru','SynthVoiceRu'])
        data=a.checked_reader(path)(f[a.DATA+a.HEART])
        pts={r.form:(1,'CONT' if r.form[1]==0x2138 else 'STAT',struct.unpack_from('<3f',a.one(r,b'DATA'))) for r in pf.walk(data,a.HEART) if r.form in ((a.HEART.lower(),0x2138),(a.HEART.lower(),0x303a))}
        assert len(pts)==2
        dist=math.dist(*[v[2] for v in pts.values()])
        print(build,'chest/crate TES distance',dist,flush=True)
        assert bool(list(close_pairs(pts)))==expected

def check(profile,files):
    global active
    active=files
    order=profile['plugins']
    a.scope(order,files,True)
    types={(a.OB,0x14):'PLYR'}  # Engine player singleton. Confirmed in d20ru48a.
    winners={}
    prior=set()
    names={}
    sources={}
    for name in order:
        master,ids,kept=scan(name,files.get(a.DATA+name,{}).get('sha256','stock'))
        a.need(set(master[:-1])<=prior,'master '+name)
        prior.add(name.lower())
        names[name]=master
        for key in ids.keys()&winners.keys():
            if key not in kept:del winners[key]
        types.update(ids)
        winners.update({k:(name,*v) for k,v in kept.items()})
        if name in MOD:sources[name]=kept
    quests={}
    counts={n:collections.Counter() for n in a.UNITS}
    bad=collections.defaultdict(list)
    doors={};locks={};holders=collections.defaultdict(list);placed={}
    texts=[]; journal=[]
    for key,(n,kind,f,cell,flags) in winners.items():
        if kind=='QUST' and not flags&32:
            quests[first(f,'EDID').rstrip(b'\0').decode('cp1252').lower()]={int.from_bytes(v,'little') for t,v in f if t=='INDX'}
    for n,rows in sources.items():
        m=MOD[n];c=counts[m];masters=names[n]
        def to(raw):return resolve(masters,raw)
        for key,(kind,fields,cell,flags) in rows.items():
            c['records']+=1
            if flags&32:
                c['deleted']+=1
                continue
            for t,v in fields:
                for raw in refs(kind,t,v):
                    if not raw:continue
                    target=to(raw)
                    c['links']+=1
                    if not resolved(types,target):
                        bad['links'].append((m,label(key),kind,t,label(target),types.get(target)))
                if t=='SCTX':
                    text=v.decode('cp1252',errors='replace').lower()
                    for q,num in re.findall(r'\b(?:getstage(?:done)?|setstage)\s+(\w+)\s*[=<>!]*\s*(\d+)',text):
                        c['stage_ops']+=1
                        if not stage_check(quests,q,int(num)):bad['stages'].append((m,label(key),q,num))
                    texts.append((n,text))
                if kind=='QUST' and t=='CNAM':journal.append((m,key,v.rstrip(b'\0').decode()))
            if key not in winners or winners[key][0]!=n:continue
            if kind in ('LVLC','LVLI'):
                c['lists']+=1
                if not valid_list(fields):bad['lists'].append((m,label(key)))
            if kind in ('REFR','ACHR','ACRE'):
                c['placed']+=1
                base=to(U(first(fields,'NAME')))
                if types.get(base)=='KEYM':holders[base].append(label(key))
                xyz=first(fields,'DATA')
                if cell and len(xyz)==24:placed[key]=(cell,types.get(base),struct.unpack_from('<3f',xyz))
                else:bad['no_position'].append((m,label(key)))
                for t,v in fields:
                    if t=='XTEL':doors[key]=to(U(v));c['doors']+=1
                    if t=='XLOC' and U(v,4):locks[key]=to(U(v,4));c['locks']+=1
            for t,v in fields:
                if t=='CNTO' and types.get(to(U(v)))=='KEYM' and U(v,4)>0:holders[to(U(v))].append(label(key))
    for key,(provider,kind,f,cell,flags) in winners.items():
        if provider in MOD or flags&32:continue
        for tag,v in f:
            if tag=='SCTX' and b'additem' in v.lower():texts.append((provider,v.decode('cp1252',errors='replace').lower()))
            if tag not in ('CNTO','NAME','LVLO'):continue
            val=resolve(names[provider],U(v,4 if tag=='LVLO' else 0))
            if types.get(val)=='KEYM':holders[val].append(label(key))
    for k in set(locks.values()):
        if k not in winners:continue
        edid=first(winners[k][2],'EDID').rstrip(b'\0').decode('cp1252').lower()
        if edid and any(re.search(r'\badditem\s+'+re.escape(edid)+r'\b',s) for _,s in texts):holders[k].append('script')
    for k in doors:
        if not pair(doors,k):bad['doors'].append((label(k),label(doors[k]),label(doors.get(doors[k]))))
    for obj,k in locks.items():
        if not key_ok(k,types,holders):bad['keys'].append((label(obj),label(k),types.get(k)))
    bad['proximity']=list(close_pairs(placed))
    blobs={n:read(files[a.DATA+n]) for n in a.TAIL}
    maps={Path(k).name:read(files[k]) for k in a.MESH}
    sync=a.sync.audit(blobs,maps,assets)
    a.need(sync['ok'],str([sync['invalid'][:3],sync['missing'][:3]]))
    a.need(a.models(files,read,True)==sync['required']==125,'models')
    ix=a.read_plugins(order,files,read,verified)
    a.verify_repairs(ix,True)
    a.verify_settlement(ix)
    a.verify_nature(ix)
    a.intersections(ix,False)
    package_entries=a.archives.losses(files,read,containers)
    packages={path:ids for path,(_,ids,_) in package_entries.items()}
    a.pose(packages,True)
    a.negative(order,files,ix,packages)
    tables=tables_for(*[files[ag.BASE+x]['source'] for x in ('.utoc','.ucas')])
    for m,key,text in journal:
        if not translated(tables,text):bad['journal'].append((m,label(key),text))
    ag.verify(ag.records(blobs[a.HEART]),tables,profile['language'],ag.dialogue())
    return dict(counts=counts,key_sources={label(k):holders[k] for k in set(locks.values())},doors=len(doors),distinct_keys=len(set(locks.values())),locks=len(locks),spatial=len(placed),journal=len(journal),sync=sync,findings=dict(bad))
@lru_cache(None)
def tables_for(toc,cas):
    return ag.unpack({ag.BASE+'.utoc':toc,ag.BASE+'.ucas':cas},lambda path:(PACK/path).read_bytes())

if __name__=='__main__':
    controls()
    if sys.argv[1:]==['--controls']:
        print('controls passed')
        raise SystemExit(0)
    a.need(not sys.argv[1:],'usage: static48.py [--controls]')
    verified={};containers={}
    assets=a.sync.read_assets(W/'komp112/assets.txt')
    failures=[]
    for key,prof in a.profiles(cat).items():
        if key[0]!='full':continue
        print('Checking',key,flush=True)
        result=check(prof,a.mapping(cat,prof))
        (REPORT/('static_'+'_'.join(key)+'.json')).write_text(json.dumps(result,indent=2,ensure_ascii=False),'utf8')
        failures.extend((key,kind) for kind,values in result['findings'].items() if values and kind!='proximity')
        print(sum((collections.Counter(row) for row in result['counts'].values()),collections.Counter()))
        print({k:v for k,v in result.items() if k not in ('counts','sync','findings','key_sources')})
        print({k:len(v) for k,v in result['findings'].items()},flush=True)
    a.need(not failures, 'inspect findings: '+repr(failures))
