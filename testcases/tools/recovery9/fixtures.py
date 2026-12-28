"""Read the three frozen catalogues. Only populate real, disposable file copies."""
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
from contextlib import contextmanager

HERE = Path(__file__).resolve().parent
WORK = next((p/'.work' for p in HERE.parents if (p/'.work/komp051').is_dir()), HERE.parents[2]/'.work')
PACKS = dict(f17=WORK/"trial047/f17", d8=WORK/"komp051/d8", d9=WORK/"komp051/d9")
PINS = dict(f17="b27f6a4bcaabb3b549e92d6960a0ecccfa873ba3272de68b451e9b4aefe04238",
            d8="ec4a9a828555fabf6bfc5dbab30505bb735566292a6cc5a34b09617d2c4a5afb",
            d9="8ca6abdb17862f7e54a738f6bd5017f514485484fcfbc567455449276cd96f0f")
ARCHIVE = WORK/"coord21/back_own1/installation.json"
SCRATCH = WORK/"tmp"
BACK_SHA = "77f54061a7a879629082ee1b32e9c1e21fca290c9ed74d4b233d1fb96c247781"
FULL = ("full", "ru", "SynthVoiceRu")
FIXED = ("fixed","en","original")

def sha(data):
    return hashlib.sha256(data).hexdigest()

def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def encode(data):
    return json.dumps(data,ensure_ascii=False,separators=(',',':')).encode()

def profiles(d):
    return {(p['id'],p['language'],p['voice']):p for p in d['profiles']+d['voiceVariants']}

def catalogue(tag):
    body=(PACKS[tag]/'catalog.json').read_bytes()
    assert sha(body)==PINS[tag]
    return json.loads(body)

def receipt(tag,key):
    if tag=='f17' and key==FULL:
        raw=ARCHIVE.read_bytes()
        assert sha(raw)==BACK_SHA
        return raw
    d=catalogue(tag)
    profile=profiles(d)[key]
    rows=[d['artifacts'][k] for k in profile['artifacts']]
    files=[dict(path=i['path'],sha256=i['sha256'],original=i['original'],bytes=i['size'],writeTime=639000000000000000) for i in rows]
    flags={'appliedConfigEdits':['quickbar.keep-visible.1']} if key[0]=='full' else {}
    # The Fixed receipts from the installer always name the bootstrap.
    entry = 'OblivionRemastered.exe' if key[0]=='fixed' else profile['launch']
    launch=dict(entry=entry,launchArguments=profile.get('launchArguments',[]),
                fingerprint=d['executableSha256'],shippingSize=160655144,shippingWriteTime=639321016186256150)
    return encode(dict(profile=key[0],language=key[1],version=d['release'],files=files,voice=key[2],
                       **flags,launch=launch,targetGame=d['gameVersion'],recipeId=PINS[tag]))

@contextmanager
def replica():
    if shutil.disk_usage(SCRATCH).free < 120*2**30 + 64*2**20:
        raise OSError("Fixture would breach the 120 GiB reserve")
    with tempfile.TemporaryDirectory(dir=SCRATCH,prefix='restore9_') as tmp:
        base=Path(tmp).resolve()
        assert base.parent==SCRATCH
        root=base/'replica'
        (root/'.komp').mkdir(parents=True)
        (root/'unmanaged.txt').write_bytes(b'leave alone')
        yield base,root
        assert (root/'unmanaged.txt').read_bytes()==b'leave alone'

def check_space(tag,key,extra=0):
    if key[2] != "original":
        raise RuntimeError("Only original-voice disk replicas are allowed")
    doc = catalogue(tag)
    needed = sum(doc["artifacts"][k]["size"] for k in profiles(doc)[key]["artifacts"])
    if shutil.disk_usage(SCRATCH).free < 120*2**30 + needed + extra + 64*2**20:
        raise OSError("Replica would breach the 120 GiB reserve")


def install(root,tag,key,copy=True):
    assert root.parent.parent==SCRATCH and root.name=='replica' and root.resolve()==root
    check_space(tag,key)
    body=receipt(tag,key)
    for row in json.loads(body)['files']:
        target=root/row['path']
        assert target.resolve().is_relative_to(root) and not target.exists()
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(PACKS[tag]/'payload'/row['sha256'],target)
    journal=root/'.komp/installation.json'
    journal.write_bytes(body)
    if copy:journal.with_name('installation.copy.json').write_bytes(body)
    return journal
