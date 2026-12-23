"""Issue 1. Run the built launcher on a private Steam library and a loopback feed."""
import hashlib, json, os, shutil, subprocess, sys, tempfile, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from PIL import Image

k = Path(__file__).resolve().parents[2]
work = k / '.work/komp_issue_1'
from komp_launcher_tree import SRC as src
app = max((src / 'bin').glob('KrinikOblivionLauncher_*.exe'), key=lambda p: p.stat().st_mtime)
live = Path('D:/Games/Oblivion/Oblivion_Remastered')
shipping = Path('OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe')
data = Path('OblivionRemastered/Content/Dev/ObvData/Data')
original = live / '_original files' / shipping
version = '1.512.105.0'
catalog = k / '.work/komp041/_work/full05/Krinik_Oblivion_Mod_Pack_0_4_1/catalog.json'
def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()
fp = json.loads(catalog.read_bytes())['executableSha256']

class Releases(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def do_GET(self):
        rows = [dict(tag_name='v0.4.1',body=f'<!-- krinik-game: {version} sha256:{fp} -->',
                     assets=[dict(name='Krinik_Oblivion_Mod_Pack_0_4_1.zip.001',size=4096,
                                  digest='sha256:'+'b'*64,browser_download_url='http://127.0.0.1:1/part')]),
                dict(tag_name='launcher-v0.5.0',body='',assets=[])]
        if getattr(self.server,'refresh',False):
            if getattr(self.server,'previous',False):rows[0]['tag_name']='v0.4.2'
            self.server.previous=True
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps(rows).encode())

def library(root):
    game = root/'steamapps/common/Oblivion Remastered'
    (game/shipping).parent.mkdir(parents=True)
    (game/data).mkdir(parents=True)
    (game/data/'AltarDeluxe.esp').touch()
    (game/'OblivionRemastered.exe').touch()
    (root/'steamapps/appmanifest_2623190.acf').write_text('"AppState" { "StateFlags" "4" "installdir" "Oblivion Remastered" }')
    return game

def screens(root, server, baseline):
    game = library(root)
    exe = game/shipping
    launch = root/app.name
    state = root/'state'
    state.mkdir()
    shutil.copyfile(app,launch)
    for case in ['dev','signed','warm','variation','different','english','unknown','short','retry','incomplete','pending_en','mixed','missing']:
        if case in ['dev','signed','retry']:
            shutil.copyfile(live/shipping if case=='dev' else original,exe)
        if case == 'variation':
            with exe.open('ab') as f: f.write(b'test overlay')
        if case in ['different','unknown']:
            with exe.open('r+b') as f:
                f.seek(0x6e06128)
                f.write(('1.513.105.0' if case=='different' else 'not.version').encode('utf-16le'))
        if case == 'short':
            with exe.open('r+b') as f: f.truncate(1024)
        if case == 'incomplete':
            assert (state/'game.txt').exists()
            (root/'steamapps/appmanifest_2623190.acf').write_text('"AppState" { "StateFlags" "2" "installdir" "Oblivion Remastered" }')
        if case=='mixed':
            other=game.parent/'Ready'
            (other/shipping).parent.mkdir(parents=True)
            (other/data).mkdir(parents=True)
            shutil.copyfile(exe,other/shipping)
            (other/'OblivionRemastered.exe').touch()
        if case=='missing':
            (other/shipping).unlink()
            exe.unlink()
            (root/'steamapps/appmanifest_2623190.acf').unlink()
        (state/'language.txt').write_text('en' if case in ('english','pending_en') else 'ru')
        screenshot=root/'frame.png'
        log=root/'KrinikOblivionLauncher.log'
        log.unlink(missing_ok=True)
        env=dict(os.environ,TEMP=str(root),TMP=str(root),KRINIK_LAUNCHER_STATE_DIR=str(state),
            KRINIK_LAUNCHER_STEAM=str(root),KRINIK_LAUNCHER_SEARCH_ROOTS=str(state),
            KRINIK_LAUNCHER_FEED=f'http://127.0.0.1:{server.server_port}/releases',
            KRINIK_LAUNCHER_DRY='1',KRINIK_LAUNCHER_SNAPSHOT=str(screenshot)+';96')
        subprocess.run([launch],cwd=root,env=env,timeout=20,check=True)
        lines=log.read_text('utf-8-sig').splitlines()
        screen=next((s for s in reversed(lines) if 'экран: ' in s),'')
        print(case,screen or lines[-6:],flush=True)
        with Image.open(screenshot) as im: im.save(work/(('before_' if baseline else '')+case+'.webp'),lossless=True)
        expected='notfound' if case=='missing' else 'steam-pending' if case in ('incomplete','pending_en') else 'noversion' if case=='short' or baseline and case=='signed' else 'found-nofiles'
        assert expected in screen,lines[-10:]
        if case=='mixed':assert 'Ready' in screen
        if case=='pending_en':assert 'Wait for Steam' in screen
        if baseline and case=='signed':break
        warn=case in ('different','english','unknown')
        assert screen.count('не проверял') + screen.count('untested') == int(warn)
        if case in ('signed','warm','variation','retry'):assert version in screen
        if case in ('english','different','incomplete','pending_en') and '--scales' in sys.argv:
            for dpi in (120,144,192,288,384):
                log.unlink()
                env['KRINIK_LAUNCHER_SNAPSHOT']=str(screenshot)+';'+str(dpi)
                subprocess.run([launch],cwd=root,env=env,timeout=24,check=True)
                assert screen.split('экран: ')[1] in log.read_text('utf-8-sig')
                with Image.open(screenshot) as frame:
                    frame.save(work/f'{case}_{dpi}.webp',lossless=True)
                    print('PASS',case,dpi,frame.size,flush=True)

if __name__=='__main__':
    print(app,sha(app))
    with tempfile.TemporaryDirectory(dir=k/'.work/tmp') as tmp, ThreadingHTTPServer(('127.0.0.1',0),Releases) as server:
        threading.Thread(target=server.serve_forever,daemon=True).start()
        try:screens(Path(tmp),server,'--baseline' in sys.argv)
        finally:server.shutdown()
