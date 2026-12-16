"""268. Confirm numeric and reload-independent birth inputs for both 0.4.0 Full load orders."""
from hashlib import sha256
import pefile
import runpy
import subprocess
import tempfile
from pathlib import Path
from readers import run, BASES
from paired import verify_pair
from ownership import EXE, DIGEST, ROOT, require
from values import verify_layout, oracle

PACK=ROOT.parent/"OblivionRemastered"
builder=runpy.run_path(str(PACK/"tools/pack050/birth_catalogue.py"))
pins={"ru":"e3fe6d0768c45d70b4216eb08f9fc8bfd1e5deecd08036f6519ff90c3c3e0f57",
      "en":"a6385d9ad531e0bb23a49ded9923f4b37cff86064c80244568a3205170df05f0"}


def bad_inputs(records,bad):
    graph=builder["catalogue"]["domain"]["graph"]
    args=dict(expected=builder["GRAPH"],without_flags=builder["WITHOUT_FLAGS"])
    points,roots,groups=graph(records,bad,**args)
    require((len(points),len(roots),len(groups))==(24,5,20),"roots")
    for fid,field in [(0x34095,b"LVLF"),(0x34096,b"LVLF"),(0xA9F5B,b"LVLD"),(0x340CF,b"LVLO")]:
        tag,rows,slots=records[fid]
        if field==b"LVLF":
            changed=rows+[(field,b"\0")]
        else:
            changed=rows.copy()
            at=next(n for n,v in enumerate(rows) if v[0]==field)
            if field==b"LVLO":
                changed.insert(at,rows[at])
            else:
                changed.pop(at)
        try:
            graph({**records,fid:(tag,changed,slots)},bad,**args)
        except ValueError as exc:
            require(str(exc) in ("missing selection rule","source inventory"),exc)
        else:
            raise ValueError("unexpected list accepted")
    return points


def test(image,lang):
    layer=builder["Full"](lang)
    blob=(PACK/"_work/birth050"/lang/"catalogue.inc").read_bytes()
    require(sha256(blob).hexdigest()==pins[lang],"wrong build input")
    records,bad,originals=builder["read"](layer)
    # build() verifies the positive placement set and every dependency,
    # including the roles outside the nine numeric reader samples.
    require(builder["build"](lang,layer,(records,bad,originals))==blob,"catalogue drift")
    points=bad_inputs(records,bad)
    wrong=points.copy()
    wrong[0x37F4A]=0x340CF
    try:
        builder["placements"](layer,wrong)
    except ValueError as exc:
        require(str(exc)=="placement mismatch",exc)
    else:
        raise ValueError("wrong placement accepted")
    truth={key:oracle(key,records,originals) for key in BASES}
    # Compile a fresh host beside the actual verified bytes. Never pick up
    # a cached binary or a similarly named include from a different trial.
    scratch=ROOT/".work/komp112"
    scratch.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=scratch) as tmp:
        host=Path(tmp)
        (host/"catalogue.inc").write_bytes(blob)
        (host/"handoff.cpp").write_bytes(Path(__file__).with_name("handoff.cpp").read_bytes())
        subprocess.run(["cl","/nologo","/DKOMP_RELEASE_BASE","/std:c++20","/utf-8","/EHsc",
                        "/O2","/MD","/W4","/WX","/I"+str(PACK/"github/mods/KrinikOblivionNPCManager"),
                        "handoff.cpp","/link","/Brepro"],cwd=host,check=True,timeout=150)
        exe=host/"handoff.exe"
        report=subprocess.run([exe],check=True,capture_output=True,text=True,timeout=30).stdout
        require("profile source "+builder["SOURCES"][lang] in report.splitlines()
                and "282 inputs, mixed group refused before delivery" in report.splitlines(),
                "wrong profile executable")
        print(lang,report.strip())
        rows=run(image,exe,truth)
    verify_pair(image,rows[:2])
    verify_pair(image,rows[7:9])
    return rows


if __name__=="__main__":
    executable=EXE.read_bytes()
    require(sha256(executable).hexdigest()==DIGEST,"image")
    with pefile.PE(data=executable,fast_load=True) as image:
        verify_layout(image)
        require(test(image,"ru")==test(image,"en"),"numeric discrepancy across languages")
    print("PASS both locales, 8 broken list inputs and 2 wrong placements rejected")
