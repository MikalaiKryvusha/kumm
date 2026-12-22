"""Replay both published feed readers from their tags in isolation."""
import json, tempfile, subprocess as sp, runpy, sys, re
from pathlib import Path
K=Path(__file__).resolve().parents[2]
work=K/'.work/komp042'
public=work/'github'
build=runpy.run_path(str(public/'KrinikOblivionLauncher/build.py'))
compiler=build['find_csc']()
fp='a'*64
base=dict(tag_name='v0.5.0',body='<!-- krinik-game: 1.512.105.0 sha256:'+fp+' -->')
patch=dict(tag_name='v0.5.3',body='<!-- krinik-series: 2 game:1.512.105.0 sha256:'+fp+' -->')
app=dict(tag_name='launcher-v'+build['version']())
if len(sys.argv)>1:
    # Plan 172 D9/D10: retain the shipped headers and the exact staged series marker.
    base=dict(tag_name='v0.4.1',body=(public/'docs/releases/0.4.1.md').read_text('utf8'))
    patch=dict(tag_name='v0.4.2',body=Path(sys.argv[1]).read_text('utf8'))
    fp=re.search('sha256:([a-f0-9]{64})',base['body'])[1]
    assert fp in patch['body']
    app=dict(tag_name='launcher-v0.5.1')
with tempfile.TemporaryDirectory(dir=work/'_work') as d:
    folder=Path(d)
    for version in ('0.4.0','0.4.1'):
        def tagged(part):
            return sp.check_output(['git','-C',public,'show',f'launcher-v{version}:KrinikOblivionLauncher/KrinikOblivion{part}.cs']).decode('utf-8-sig')
        raw=tagged('Updates')
        start=raw.index('static class Feed')
        fields=raw[start:raw.index('\n',raw.index('const string BUILD_PREFIX',start))]
        parser=raw[raw.index('    public static Answer Parse(string json)'):raw.index('\n',raw.index('public static ReleaseNumber ParseVersion(string text)'))]
        decl='using System; using System.Collections.Generic; using System.Text.RegularExpressions; using System.Globalization; using System.Web.Script.Serialization;\n'
        src=folder/'Reader.cs'
        src.write_text(decl+fields+'\n'+parser+'\n}\n'+'''
class Games { public static void Learn(string f,string v){} }
class Test {
    static int Main(string[] args) {
        var feed=Feed.Parse(System.IO.File.ReadAllText("feed.json"));
        var actual=feed.BuildFor(args[2]);
        return (actual?.Tag??"none")==args[0] && feed.Launcher?.Tag==args[1] ? 0:1;
    }
}
''','utf8')
        (folder/'Version.cs').write_text(tagged('Version'),'utf8')
        sp.run([compiler,'-nologo','-langversion:latest','-r:System.Web.Extensions.dll','-out:reader.exe','Reader.cs','Version.cs'],cwd=folder,check=True)
        for items,want in [([app,base,patch],base['tag_name']),([patch,base,app],base['tag_name']),([app,patch],'none'),
                           ([base,dict(patch,body=patch['body']+'\n'+base['body'].splitlines()[0]),app],patch['tag_name'])]:
            (folder/'feed.json').write_text(json.dumps(items),'utf8')
            sp.run([folder/'reader.exe',want,app['tag_name'],fp],cwd=folder,check=True,timeout=10)
            print(version,'selected',want)
        print(version,'PASS both orders, missing base, negative control: a stray old marker exposes the patch')
