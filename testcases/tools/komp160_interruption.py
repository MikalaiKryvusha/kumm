"""Compile disposable parents with stop points around the real self-update calls.
No instrumentation enters the product. Each normal restart runs the launcher's real Main.
"""
import hashlib
import json
import os
from pathlib import Path
import runpy
import subprocess as sp
import tempfile
import threading
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer

k=Path(__file__).resolve().parents[2]
src=k/'.work/komp042/github/KrinikOblivionLauncher'
build=runpy.run_path(str(src/'build.py'))
version=build['version']()
current=src/'bin'/f'KrinikOblivionLauncher_{version}.exe'
payload=current.read_bytes()
sha=lambda data:hashlib.sha256(data).hexdigest()
host=r'''
using System;
using System.IO;
using System.Reflection;
class Boundary {
    public static void Stop(string name) {
        if(Environment.GetEnvironmentVariable("KOMP_TEST_STOP")!=name)return;
        File.WriteAllText("boundary",name);
        Environment.Exit(71);
    }
    [STAThread] static int Main(string[] args) {
        if(!File.Exists("fixture-only") || !KrinikOblivionLauncher.Dry)return 99;
        if(args.Length==0) {
            typeof(KrinikOblivionLauncher).GetMethod("Main",BindingFlags.NonPublic|BindingFlags.Static)
                .Invoke(null,new object[]{args});
            return 0;
        }
        if(args[0]=="--after-update")return 98;
        using var owner=LauncherInstance.Enter();
        if(owner==null)return 97;
        var feed=Feed.Parse(File.ReadAllText("release.json"));
        var message=SelfUpdate.Run(feed.Launcher,new Job());
        Console.WriteLine(message??"ready");
        return message==null?0:96;
    }
}
'''
class Local(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def do_GET(self):
        blob={'/current':payload,'/unready':unready}.get(self.path,b'[]')
        self.send_response(200)
        self.send_header('Content-Length',str(len(blob)))
        self.end_headers()
        try:self.wfile.write(blob)
        except (BrokenPipeError,ConnectionResetError,ConnectionAbortedError):pass

def build_host(name,unique):
    changes=[
        ('done => job.Set(done, asset.Size), () => false',
         'done => { job.Set(done, asset.Size); if(done>0 && done<asset.Size)Boundary.Stop("partial"); }, () => false'),
        ('File.Replace(fresh, self, old);',
         'Boundary.Stop("verified"); File.Replace(fresh, self, old); Boundary.Stop("promoted");'),
        ('if (!MoveFileEx(old, self, ReplaceExisting | WriteThrough))',
         'Boundary.Stop("before-rollback"); if (!MoveFileEx(old, self, ReplaceExisting | WriteThrough))'),
        ('try { File.Delete(fresh); } catch (IOException)',
         'Boundary.Stop("rolled-back"); try { File.Delete(fresh); } catch (IOException)')]
    path=src/'KrinikOblivionUpdates.cs'
    body=path.read_text('utf-8-sig')
    for old,new in changes:
        assert body.count(old)==1,old
        body=body.replace(old,new)
    modified=root/'Updates.cs'
    modified.write_text(body,'utf8')
    wrapper=root/'Boundary.cs'
    wrapper.write_text(host.replace('return 98;',f'return {unique};'),'utf8')
    target=root/name
    sp.run([build['find_csc'](),'-nologo','-langversion:latest','-optimize+','-main:Boundary',
            '-out:'+str(target),*['-r:'+str(build['FRAMEWORK_DIR']/x) for x in build['REFERENCES']],
            *[f'-resource:{x},res.{x.name}' for x in sorted((src/'res').iterdir()) if x.is_file()],
            *[x for x in build['SOURCES'] if x!=path],modified,wrapper],check=True)
    return target.read_bytes()

with tempfile.TemporaryDirectory(dir=k/'.work/tmp') as tmp,ThreadingHTTPServer(('127.0.0.1',0),Local) as server:
    root=Path(tmp)
    original=build_host('original.exe',98)
    unready=build_host('unready.exe',91)
    assert len({sha(original),sha(unready),sha(payload)})==3
    url='http://127.0.0.1:'+str(server.server_port)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
        for stop in ('partial','verified','promoted','before-rollback','rolled-back'):
            here=root/stop
            here.mkdir()
            target=here/'Launcher.exe'
            target.write_bytes(original)
            (here/'fixture-only').touch()
            (here/'OblivionRemastered.exe').write_bytes(b'fixture')
            (here/'.komp').mkdir()
            receipt=here/'.komp/installation.json'
            receipt.write_bytes(b'{"version":"0.4.1","language":"ru","profile":"fixed"}')
            prior=receipt.read_bytes()
            stale=stop in ('before-rollback','rolled-back')
            remote=unready if stale else payload
            def offer(data,route):
                row=dict(name=current.name,size=len(data),state='uploaded',digest='sha256:'+sha(data),browser_download_url=url+route)
                (here/'release.json').write_text(json.dumps([dict(tag_name='launcher-v'+version,assets=[row])]),'utf8')
            offer(remote,'/unready' if stale else '/current')
            env=dict(os.environ,TEMP=str(here),TMP=str(here),KRINIK_LAUNCHER_DRY='1',
                     KRINIK_LAUNCHER_FEED=url+'/releases',KRINIK_LAUNCHER_STATE_DIR=str(here/'state'),
                     KRINIK_LAUNCHER_SEARCH_ROOTS=str(here),KRINIK_LAUNCHER_STEAM=str(here),
                     KRINIK_LAUNCHER_NOACTIVATE='1',KRINIK_LAUNCHER_SNAPSHOT=str(here/'reopen.png')+';96')
            r=sp.run([target,'test-update'],cwd=here,env=dict(env,KOMP_TEST_STOP=stop),timeout=55)
            assert r.returncode==71 and (here/'boundary').read_text()==stop,(stop,r.returncode)
            expected=remote if stop in ('promoted','before-rollback') else original
            assert target.read_bytes()==expected and receipt.read_bytes()==prior
            if stop=='partial':assert 0<(here/'Launcher.exe.new').stat().st_size<len(payload)
            sp.run([target],cwd=here,env=env,check=True,timeout=30)
            assert (here/'reopen.png').stat().st_size>1000 and receipt.read_bytes()==prior
            if expected!=payload:
                offer(payload,'/current')
                env['KRINIK_LAUNCHER_SNAPSHOT']=str(here/'retry.png')+';96'
                sp.run([target,'test-update'],cwd=here,env=env,check=True,timeout=55)
                assert (here/'retry.png').stat().st_size>1000
            assert target.read_bytes()==payload and receipt.read_bytes()==prior
            print('PASS',stop,'path',sha(expected)[:12],'final',sha(payload)[:12],flush=True)
    finally:server.shutdown()
