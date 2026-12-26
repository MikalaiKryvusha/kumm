"""Pages of a launcher release before it goes out. komp_launcher_pages.py <public tree> <work folder> <version>

The work folder holds release/ with the one EXE. Digest, size and Defender report have to agree in the notes and in the README, in both
languages, every picture and link of the notes has to exist in the tree. Writes a preview of both pages and release.json into the work folder.
The Defender report comes from komp_defender.ps1 -File <exe> -ExpectedHash <sha>. It lies beside that script afterwards, move it into docs/releases.
Trigger: by hand, before a launcher release. Work: two pages, about a second. [TESTED: 2026-12-23 · testcases/reports/2026-12-23_launcher052.md, run 16, a wrong number is refused]
"""
from pathlib import Path
import subprocess as sp,hashlib, json,base64,re,sys
from bs4 import BeautifulSoup
w=Path(sys.argv[2]).resolve()
version=sys.argv[3]
root=Path(sys.argv[1]).resolve()
repo='https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack'
raw='https://raw.githubusercontent.com/MikalaiKryvusha/krinik-oblivion-mod-pack/main/'
name=f'KrinikOblivionLauncher_{version}.exe'
app=w/'release'/name
sha=hashlib.sha256(app.read_bytes()).hexdigest()
report=f'docs/releases/KrinikOblivionLauncher_{version}_Defender.txt'
evidence=(root/report).read_text('utf-8-sig')
assert name in evidence and sha in evidence and str(app.stat().st_size) in evidence and 'found no threats' in evidence
assert len(list((w/'release').iterdir()))==1
download=f'{repo}/releases/download/launcher-v{version}/{name}'
scan=f'{repo}/blob/launcher-v{version}/{report}'
notes=root/f'docs/releases/launcher-{version}.md'
for f in [notes,root/'README.md']:
    s=f.read_text('utf8')
    assert all(phrase not in s.lower() for phrase in ['virustotal','trapmine','0.4.1_microsoft','launcher-v0.4.1/','launcher_0.4.1.exe','0.4.1_defender'])
    html=sp.check_output(['pandoc','-f','gfm','-t','html5','--wrap=none',f]).decode()
    doc=BeautifulSoup(html,'html.parser')
    for href in [download,scan]:assert len(doc.find_all('a',href=href))==2,href
    for anchor in doc.find_all('a',href=download):
        par=anchor.find_parent('p')
        info=par.find_next_sibling('p')
        assert name in info.text and sha in info.text
        assert info.find_next_sibling('p').find('a')['href']==scan
    if f==notes:
        # [OWNER] 27 December 2026 00:21 Minsk, KOMP_RELEASE_NOTES.md: no failure on the storefront.
        words=doc.get_text(' ')+' '.join(i.get('alt','') for i in doc.find_all('img'))
        gloom=re.findall(r'\b(?:не запустил\w*|неудач\w*|завис\w*|упал\w*|паден\w*|вылет\w*|ошибк\w*|прерва\w*|did not start|fail\w*|crash\w*|stuck|hang\w*|interrupt\w*|errors?)\b',words,re.I)
        assert not gloom,('a failure on the storefront',gloom)
        assert not doc.find('h1') and doc.find('img')['width']=='960'
        assert [x.text for x in doc.find_all('h2')]==['Русский','English']
        items=len(doc.find_all("li"))
        assert items>=2 and items%2==0,items  # the same number of points in both languages
        for url in [x['href'] for x in doc.find_all('a') if '/blob/main/' in x['href']]:
            assert (root/url.split('/blob/main/')[1].split('#')[0]).is_file()
        for img in doc.find_all('img'):
            if not img['src'].startswith(raw): continue
            file=root/img['src'].removeprefix(raw)
            img['src']='data:image/webp;base64,'+base64.b64encode(file.read_bytes()).decode()
    else:
        for img in doc.find_all('img'):
            if img['src'].startswith('art/'):img['src']=(root/img['src']).as_uri()
    print(f.name,'PASS',len(doc.find_all('a',href=download)),sha)
    title=f'Krinik Oblivion Mod Pack Launcher {version}' if f==notes else 'README'
    preview='<!doctype html><meta charset="utf-8"><title>'+title+'</title><style>body{max-width:1012px;margin:32px auto;padding:24px;color:#1f2328;font:16px/1.5 "Segoe UI",sans-serif}h1,h2{padding-bottom:.3em;border-bottom:1px solid #d1d9e0;font-weight:600}li+li{margin-top:.25em}a{color:#0969da}img{max-width:100%;height:auto}code{overflow-wrap:anywhere;padding:.2em .4em;border-radius:6px;background:#eff1f3;font-size:85%}hr{border:2px solid #d1d9e0;margin:32px 0}</style><h1>'+title+'</h1>'+str(doc)
    (w/(f.stem+'.html')).write_text(preview,'utf8')
(w/'release.json').write_text(json.dumps(dict(tag=f'launcher-v{version}',name=f'Krinik Oblivion Mod Pack Launcher {version}',latest=False,asset=name,sha256=sha,bytes=app.stat().st_size,notes=notes.relative_to(root).as_posix(),defender=report),indent=2))

