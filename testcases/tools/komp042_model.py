"""Dry publisher/client replay on real inventories. No network or game installation."""
import hashlib, json, os, runpy, subprocess as sp, tempfile, threading
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
K=Path(__file__).resolve().parents[2]
work=K/'.work/komp042'
full=K/'.work/komp041/_work/full05'
old=K.parent/'OblivionRemastered/releases/0.4.0-rc1/release_v0.4.0'
patch=work/'_work/replay159'
src=work/'github/KrinikOblivionLauncher'
builder=runpy.run_path(str(src/'build.py'))
unit=runpy.run_path(str(work/'github/pack/cumulative.py'))['units']
ref=json.loads((full/'delivery/manifest.json').read_bytes())
budget=runpy.run_path(str(work/'tools/pack041/transfer_budget.py'))['budget'](full/ref['root'],ref)
catalog=json.loads((full/ref['root']/'catalog.json').read_bytes())
fp=catalog['executableSha256']

def release(folder,name,kind,tag):
    raw=(folder/name).read_bytes()
    m=json.loads(raw)
    marker='krinik-game: ' if kind=='base' else 'krinik-series: 2 game:'
    pin='' if kind=='base' else ' base:'+m['base']['sha256']
    rows=unit(m)
    for k in m.get('base',{}).get('assets',[]): del rows[k]
    rows[name]=(len(raw),hashlib.sha256(raw).hexdigest())
    return dict(tag_name=tag,body=f'<!-- {marker}1.512.105.0 sha256:{fp}{pin} -->',
                assets=[dict(name=n,size=s,digest='sha256:'+h,browser_download_url=f'http://127.0.0.1/{kind}/{n}') for n,(s,h) in rows.items()])
base=release(old,'manifest.json','base','v0.4.0')
target=release(patch,'cumulative.json','patch','v0.4.1')
current=builder['version']()
url=f'https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/download/launcher-v{current}/'
binary=dict(name=f'KrinikOblivionLauncher_{current}.exe',size=100,state='uploaded',
            digest='sha256:'+fp,browser_download_url=url+f'KrinikOblivionLauncher_{current}.exe')
launcher=dict(tag_name='launcher-v'+current,assets=[binary])
with tempfile.TemporaryDirectory(dir=work/'_work') as tmp:
    root=Path(tmp)
    env=dict(os.environ,KRINIK_LAUNCHER_STATE_DIR=tmp,KRINIK_LAUNCHER_DRY='1')
    exe=root/'model.exe'
    sp.run([builder['find_csc'](),'-nologo','-langversion:latest','-main:Model042','-out:'+str(exe),
        *['-r:'+str(builder['FRAMEWORK_DIR']/name) for name in builder['REFERENCES']],
        *src.glob('*.cs'),Path(__file__).with_suffix('.cs')],check=True)
    (root/'inventory.json').write_bytes((patch/'cumulative.json').read_bytes())
    data=root/'feed.json'
    def check(feed,launcher_version,installed,expected,resolve=False,fail=False):
        data.write_text(json.dumps(feed),'utf8')
        args=[exe,data,fp,launcher_version,installed,expected]
        if resolve:args+=[patch/'cumulative.json',full/ref['root']]
        r=sp.run(args,cwd=root,env=env,capture_output=True,timeout=25)
        if fail:
            assert r.returncode==1 and b'InvalidDataException' in r.stderr,r.stderr
            return
        assert r.returncode==0,r.stderr
        if resolve:
            lines=r.stdout.decode().splitlines()[1:]
            assert len(lines)==8
            for line in lines:
                key,total,inherited=line.split()
                ver=key.split('/')
                if (ver[1]=='ru')==(ver[2]=='SynthVoiceRu'):key='/'.join(ver[:2])
                units=budget[key]
                assert int(total)==sum(v[0] for v in units.values())
                assert int(inherited)==sum(v[0] for k,v in units.items() if k in base_units)
            print('8 budgets: PASS')
    base_units=unit(json.loads((old/'manifest.json').read_bytes()))
    for items in [[launcher,target,base],[base,target,launcher]]:
        check(items,'0.4.1','0.4.0','Launcher')
        check(items,current,'0.4.0','Pack',True)
        check(items,'0.5.1','0.4.0','Pack')
        check(items,'0.4.1','0.4.1','Launcher')
        check(items,current,'0.4.1','None')
    # The same digits can name independent releases. Only the matching product may advance.
    # The two tags can share a number. Use the actual 0.4.0 inventory as the legacy full control.
    same=base
    (root/'inventory.json').write_bytes((old/'manifest.json').read_bytes())
    original=launcher
    legacy='0.4.0'
    assetname=f'KrinikOblivionLauncher_{legacy}.exe'
    launcher=dict(tag_name='launcher-v'+legacy,assets=[dict(binary,name=assetname,
             browser_download_url=url.replace(current,legacy)+assetname)])
    check([same,launcher],legacy,'0.3.0','Pack')
    check([launcher,same],'0.3.0',legacy,'Launcher')
    check([same,launcher],legacy,legacy,'None')
    launcher=original
    (root/'inventory.json').write_bytes((patch/'cumulative.json').read_bytes())
    check([target,base],current,'0.4.0','Unavailable')
    no_state=dict(binary)
    del no_state['state']
    for invalid in [[dict(binary,browser_download_url=url+'manifest.json')],[no_state],[],[binary,binary],[dict(binary,size={})],[dict(binary,state='starter')],[dict(binary,size=0)],[dict(binary,digest='')],
                    [dict(binary,name='other.exe')],[dict(binary,browser_download_url='')]]:
        check([dict(launcher,assets=invalid),target,base],'0.4.1','0.4.0','Unavailable')
    check([launcher,target,base],'0.4.1','0.4.0','Launcher')
    check([dict(launcher,assets=[dict(binary,name='KrinikOblivionLauncher.exe',browser_download_url=url+'KrinikOblivionLauncher.exe')])],'0.4.1','0.4.0','Launcher')
    check([target],current,'0.4.0','Unavailable')
    check([dict(base,assets=[])],current,'0.3.0','Unavailable')
    unknown=dict(target,body=target['body'].replace('series: 2','series: 3'))
    for items in [[launcher,unknown],[unknown,launcher]]:
        check(items,'0.4.1','0.4.0','Launcher')
        check(items,current,'0.4.0','None')
    for bad in ['manifest.json',next(iter(json.loads((patch/'cumulative.json').read_bytes())['base']['assets']))]:
        asset=next(x for x in base['assets'] if x['name']==bad)
        prev=asset['digest']
        asset['digest']='sha256:'+'1'*64
        check([base,target,launcher],current,'0.4.0','Unavailable',True,True)
        asset['digest']=prev
    check([base,target,launcher],current,'0.4.0','Pack',True)
    metadata=next(a for a in target['assets'] if a['name']=='cumulative.json')
    good=(patch/'cumulative.json').read_bytes()
    def inject(raw):
        (root/'inventory.json').write_bytes(raw)
        metadata.update(size=len(raw),digest='sha256:'+hashlib.sha256(raw).hexdigest())
    standalone=release(full/'delivery','manifest.json','base','v0.4.1')
    standalone['body']+='\n<!-- krinik-voice: independent -->'
    (root/'inventory.json').write_bytes((full/'delivery/manifest.json').read_bytes())
    for missing in ('catalog.json',next(e['path'] for e in ref['files'] if e['path'].startswith('payload/'))):
        row=next(e for e in ref['files'] if e['path']==missing)
        name=row.get('asset') or row.get('group') or row['parts'][0]['asset']
        partial=dict(standalone,assets=[a for a in standalone['assets'] if a['name']!=name])
        check([launcher,partial],current,'0.4.0','Unavailable')
    check([launcher,standalone],current,'0.4.0','Pack')
    print('PASS standalone missing catalog and payload, complete retry')
    raw=json.dumps(dict(ref,requiredOperations=['futureAction'])).encode()
    (root/'inventory.json').write_bytes(raw)
    badmeta=dict(next(a for a in standalone['assets'] if a['name']=='manifest.json'),
                 size=len(raw),digest='sha256:'+hashlib.sha256(raw).hexdigest())
    archive=dict(badmeta,name='Krinik_Oblivion_Mod_Pack_0_4_1.zip.001')
    mixed=dict(standalone,body=base['body'],assets=[badmeta,archive])
    check([launcher,mixed],current,'0.4.0','Unavailable')
    print('PASS no ZIP bypass of unsupported declaration')
    for invalid in [None,[],['futureAction'],['voiceVariants','voiceVariants'],['voiceVariants',True]]:
        doc=json.loads(good)
        if invalid is None:del doc['requiredOperations']
        else:doc['requiredOperations']=invalid
        inject(json.dumps(doc).encode())
        check([launcher,base,target],current,'0.4.0','Unavailable')
    inject(good)
    check([launcher,base,target],current,'0.4.0','Pack',True)
    print('PASS missing, empty, unsupported, duplicate and malformed operations, retry')
    print('PASS priority, boundary, tag order, missing base, swapped identities and retry')
    hits=[]
    class Pages(BaseHTTPRequestHandler):
        def log_message(self,*args):pass
        def do_GET(self):
            hits.append(self.path)
            self.send_response(200)
            if self.path=='/releases':
                self.send_header('Link','<'+address+'?page=2>; rel="next"')
            self.end_headers()
            if self.path=='/cumulative.json':
                self.wfile.write((patch/'cumulative.json').read_bytes())
                return
            self.wfile.write(json.dumps([target] if self.path=='/releases' else [base,launcher]).encode())
    with ThreadingHTTPServer(('127.0.0.1',0),Pages) as server:
        address='http://127.0.0.1:'+str(server.server_port)+'/releases'
        next(a for a in target['assets'] if a['name']=='cumulative.json')['browser_download_url']=address.rsplit('/',1)[0]+'/cumulative.json'
        threading.Thread(target=server.serve_forever,daemon=True).start()
        try:
            for running,want in [('0.4.1','Launcher'),(current,'Pack')]:
                hits.clear()
                sp.run([exe,'--network',fp,running,'0.4.0',want],cwd=root,
                       env=dict(env,KRINIK_LAUNCHER_FEED=address),check=True,timeout=12)
                assert hits==['/releases','/releases?page=2']+(['/cumulative.json'] if want=='Pack' else []),hits
            print('PASS remote discovery in two pages, zero payload requests')
        finally:
            server.shutdown()
