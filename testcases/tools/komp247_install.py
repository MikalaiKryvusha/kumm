"""Run the 0.4.1 Fixed EN recipe through the 0.5.0 assembly and compare original files."""
import threading
from http.server import ThreadingHTTPServer
import os, runpy, shutil, subprocess, tempfile
from pathlib import Path
from komp247 import app, src, live, original, shipping, catalog, k, data, sha, library, fp, Releases
build=runpy.run_path(str(src/'build.py'))
with tempfile.TemporaryDirectory(dir=k/'.work/tmp') as tmp:
    root=Path(tmp)
    host=root/'test.exe'
    game=library(root)
    env=dict(os.environ,TEMP=tmp,TMP=tmp,KRINIK_LAUNCHER_DRY='1',KRINIK_LAUNCHER_STATE_DIR=tmp)
    subprocess.run([build['find_csc'](),'-nologo','-langversion:latest','-out:'+str(host),
                    Path(__file__).with_name('komp247.cs')],check=True,cwd=root)
    (game/'fixture-only').touch()
    plugin=data/'Plugins.txt'
    shutil.copyfile(live/'.komp/originals'/plugin,game/plugin)
    shutil.copyfile(live/'OblivionRemastered.exe',game/'OblivionRemastered.exe')
    shutil.copyfile(original,game/shipping)
    (game/'save.sav').write_text('untouched')
    def run(mode):
        subprocess.run([host,app,catalog.parent,mode,fp],cwd=game,env=env,check=True,timeout=100)
    def files():
        return {f.relative_to(game):sha(f) for f in game.rglob('*') if f.is_file() and '.komp' not in f.parts}
    required=game/data/'AltarDeluxe.esp'
    required.unlink()
    run('unsupported')
    shutil.copyfile(live/data/'AltarDeluxe.esp',required)
    acf=root/'steamapps/appmanifest_2623190.acf'
    manifest=acf.read_text()
    acf.write_text(manifest.replace('"4"','"2"'))
    run('invalid')
    (root/'fixture-only').touch()
    state=root/'state'
    state.mkdir()
    (state/'game.txt').write_text(str(game),'utf-8')
    with ThreadingHTTPServer(('127.0.0.1',0),Releases) as http:
        http.refresh=True
        threading.Thread(target=http.serve_forever,daemon=True).start()
        settings=dict(env,KRINIK_LAUNCHER_STATE_DIR=str(state),KRINIK_LAUNCHER_STEAM=tmp,
                      KRINIK_LAUNCHER_FEED=f'http://127.0.0.1:{http.server_port}/releases',
                      KRINIK_LAUNCHER_SEARCH_ROOTS=str(state),KRINIK_LAUNCHER_NOACTIVATE='1')
        try:subprocess.run([host,app,catalog.parent,'window','refresh'],cwd=root,env=settings,check=True,timeout=45)
        finally:http.shutdown()
    if settings.get('KRINIK_LAUNCHER_PERF'):
        for line in (root/'KrinikOblivionLauncher.log').read_text('utf-8-sig').splitlines():
            if 'Launcher.Refresh' in line or 'MetalWindow.Render' in line or 'Game SHA256' in line:
                print(line,flush=True)
    assert acf.read_text()==manifest
    shutil.copyfile(original,game/shipping)
    for case in ['stage','commit','signed','different','dev']:
        shutil.copyfile(live/shipping if case=='dev' else original,game/shipping)
        if case=='different':
            with (game/shipping).open('r+b') as f:
                f.seek(0x6e06128)
                f.write('1.513.105.0'.encode('utf-16le'))
        before=files()
        run(case if case in ['stage','commit'] else 'install')
        after=files()
        if case in ['stage','commit']:del before[shipping],after[shipping]
        assert before==after,(before.keys() ^ after.keys(),case)
        print('PASS original files',case,flush=True)
