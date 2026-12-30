"""Offline export of the two reviewed releases. No server, game, installation or decisions.
[TESTED: 2026-12-30 · testcases/reports/2026-12-30_coord46.md]
"""
from pathlib import Path
import copy
import hashlib
import json
import re
import sys
import tempfile
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"tools"))
import public_icon_gallery as gallery

PAGE = gallery.WORK/"current.html"
# The top mip and the WebP actually displayed are separate evidence.
# These values come from the independently decoded f17 and d19 exports.
VISIBLE = {
    "en": dict(
        t_iconbeer="a71aca714d630db524268d103f3ddeefbf787ee97596ade1d2a54e1e30f22dff",
        t_iconflour="791e0b56d26b70d4f204a6436b2d4dbc56360f5a28d5a933c1581743e3e1fcc0",
        t_iconbroadsheet="1ddbf1f434b47c217f86dbdcc6e22a11380e4c8b3a7f0d77c8e5c4cd7a239913",
        t_ki096906ceb2e3c37e_="26e4836f265e77d2a572ccf353a665bec71ab8270f09a0075c9a90e8f475feee",
        t_ki7792eef9aa6a6e89_="85860c6e8dcd08fb4b41bf424f74d2f6464ef470b54bdf388acb701379ad2663"),
    "ru": dict(
        t_iconbeer="a76642e63cbf5ede7cb9c73a649fbe781b500aea79de61bd88c950869f1c20c2",
        t_iconflour="beb43bd261db86ecfcbfa55c1ebea198b2d8717a81c88ab743fb3ac441cdf009",
        t_iconbroadsheet="015864407e260c03577f59285eaed7a0f9d10bffb8be0e8fea3800d156ecafdb",
        t_ki096906ceb2e3c37e_="744f83ff3a755a307344598521b5a14ab67b83c51693573cc690e8ba1729676a",
        t_ki7792eef9aa6a6e89_="856077e9621956e9fb5927d2e234a04a69eaeef21c5d419d0f8edcb91220fb4f")
}
PACKS = {version:gallery.WORK.parent/row[0] for version,row in gallery.RELEASES.items()}
TARGET = {
    # Independent first-mip hashes, recorded from f17 and d19.
    "en": {
        "t_iconbeer":"1607ed6e28a7e910b14afb8df71a3fecfca9138948df949ec58ddbb1fe555659",
        "t_iconflour":"9dda6f4474cfaa1b96afc050ca8fdbe0c48af65ac065460f8729dcb02bbe4668",
        "t_iconbroadsheet":"b2f149540c9dc9b5293286f3d5a6a8afdbb109540cbd1e0793da78e82ed4fb30",
        "t_ki096906ceb2e3c37e_":"5e39a3e53dac38d5f480e08c86a45a2e64a5f81cf79c405d7ec3cbe46bcc143f",
        "t_ki7792eef9aa6a6e89_":"4cd4a6b23dea0b4f354e1b06f38ae272291fb91404fbe10448f3fc685e099c74",
    },
    "ru": {
        "t_iconbeer":"4fa176c67d881bba924802791466b78122ba314053f4d34043bbdd2199588d0b",
        "t_iconflour":"0b661486fad615c7456efc944cbe8217bd4f970f5cf65114e8be256184531436",
        "t_iconbroadsheet":"ae9e99027a9ddc71b461f5a049973027fe9a34deaad76728a149191518086a42",
        "t_ki096906ceb2e3c37e_":"9abbeb134eeabfb990f2a2fd8c2cca567b4c6e85878a4a648bee89575c0d825c",
        "t_ki7792eef9aa6a6e89_":"6afe29479a270ebbdabf28e2ab79616702867d041794fced0040b2ae0bb118f7",
    }
}


def check(ok,reason):
    if not ok:
        raise AssertionError(reason)


def reject(call,reason):
    try:
        call()
    except ValueError as exc:
        check(reason in str(exc),str(exc))
        return
    raise AssertionError("accepted "+reason)


def read(page):
    return json.loads(page.split('<script id="data" type="application/json">')[1].split('</script>')[0])


def verify(out,version,original):
    pages = []
    for lang,label in (("ru","index"),("en","en")):
        text = (out/"icons"/(label+".html")).read_text("utf8")
        check("Krinik Oblivion · "+version in text and "Krinik Oblivion "+version in text,"stale version")
        check('lang="'+lang+'"' in text and "online=false" in text and "fetch(" not in text,"private page")
        rows = read(text)
        check(len(rows)==(1011 if version=="0.5.0" else 1013),"wrong count")
        check(gallery.identity(rows) in text,"not the resulting content identity")
        check(gallery.identity(original) in text and "draft?.sha===i.sha" in text,"lost historical decisions")
        check(len({i["key"] for i in rows})==len(rows),"key collision")
        for i,row in enumerate(rows):
            check(row["n"]==i+1,"review number changed")
            key = row["key"]
            if i<len(original):
                old = original[i]
                check(key==old["key"] and row["group"]==old["group"],"card moved")
                if key not in gallery.TEXT:
                    check(row["sha"]==old["sha"] and row["refs"]==old["refs"],"other decision changed")
            if Path(key).stem in TARGET[lang]:
                check(row["sha"]==TARGET[lang][Path(key).stem],"crossed language")
            file = out/"icons"/row["image"]
            actual = hashlib.sha256(file.read_bytes()).hexdigest()
            check(file.name==actual+".webp","bad image address")
            if Path(key).stem in VISIBLE[lang]:
                check(actual==VISIBLE[lang][Path(key).stem],"wrong visible art")
        for key in ("DrinkAle","DrinkMead","DrinkBeer","SE39DrinkMead","FGC03NewheimBeer",
                    "DaedricLavaWhiskey01","HouseServantMead"):
            row, = [r for r in rows if key in r["refs"]]
            expected = {"DrinkAle":1012,"DrinkMead":1013}.get(key,584) if version=="0.6.0" else 584
            check(row["n"]==expected,"incorrect path "+key)
        pages.append(hashlib.sha256(text.encode()).hexdigest())
    return pages


def run(home):
    original = read(PAGE.read_text("utf8"))
    before = hashlib.sha256(PAGE.read_bytes()).hexdigest()
    outputs = {}
    check(gallery.PAGE == PAGE, "stale default snapshot")
    swapped = home / "swapped.html"
    swapped.write_text(PAGE.read_text("utf8").replace(original[0]["image"], original[1]["image"], 1), "utf8")
    reject(lambda:gallery.build(home/"refused",swapped),"unreviewed gallery snapshot")
    check(not (home/"refused").exists(),"wrote unreviewed output")
    for version,pack in PACKS.items():
        out = home/version
        gallery.build(out,version=version,pack=pack)
        outputs[version] = verify(out,version,original)
        # A wrong-language image may have a perfectly valid filename and metadata.
        en = out/"icons/en.html"
        clean = en.read_bytes()
        en.write_bytes(clean.replace(VISIBLE["en"]["t_iconbroadsheet"].encode(),
                                     VISIBLE["ru"]["t_iconbroadsheet"].encode()))
        try:
            verify(out,version,original)
        except AssertionError as exc:
            check(str(exc)=="wrong visible art",str(exc))
        else:
            raise AssertionError("accepted wrong-language newspaper")
        finally:
            en.write_bytes(clean)
        cat = json.loads((pack/"catalog.json").read_bytes())
        for part in ("profiles","voiceVariants"):
            for index in range(4):
                bad = copy.deepcopy(cat)
                row = bad[part][index]
                row["language"] = "ru" if row["language"]=="en" else "en"
                reject(lambda:gallery.sources(bad),"")
                gallery.sources(cat)
        bad = copy.deepcopy(cat)
        row, = [p for p in bad["profiles"] if p["id"]=="full" and p["language"]=="en"]
        row["artifacts"] = [k for k in row["artifacts"] if not k.endswith("KrinikOblivionIcons_English_P.utoc")]
        reject(lambda:gallery.sources(bad),"wrong archive")
        reject(lambda:gallery.build(out,PAGE,version="0.4.7",pack=pack),"unsupported")
        foreign = PACKS["0.5.0" if version=="0.6.0" else "0.6.0"]
        reject(lambda:gallery.build(out,PAGE,version=version,pack=foreign),"unapproved")
        # A partial reader result never replaces the existing output.
        choices = gallery.localized(pack,version)
        damaged = copy.deepcopy(choices)
        del damaged["en"][next(iter(gallery.TEXT))]
        with patch.object(gallery,"localized",return_value=damaged):
            reject(lambda:gallery.build(out,PAGE,version=version,pack=pack),"missing texture")
        check(verify(out,version,original)==outputs[version],"damaged export leaked")
        gallery.build(out,PAGE,version=version,pack=pack)
        check(verify(out,version,original)==outputs[version],"different repeat")
        print(version,"both locales, all stable cards, eight language faults, missing overlay and picture, old and crossed version, retry passed")
    check(hashlib.sha256(PAGE.read_bytes()).hexdigest()==before,"review input was modified")
    return outputs


if __name__=="__main__":
    with tempfile.TemporaryDirectory() as temp:
        print(run(Path(temp)))
