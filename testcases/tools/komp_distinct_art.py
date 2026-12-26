"""Prepare an independent trial of additional Full inventory artwork.

The package builder consumes item_art.json and item_art/*.webp. This tool
never edits the pack sources, the live votes, or the installed game.
[TESTED: 2026-12-26 · approved and pilot routes, testcases/reports/2026-12-26_komp050_distinct_art.md]
"""
import argparse
import base64
import hashlib
import io
import json
import os
from pathlib import Path
import tempfile

from PIL import Image
import komp_shared_icons as a
import komp_reuse_icons as reuse


def digest(data):
    return hashlib.sha256(data).hexdigest()


def review(snapshot, decisions, *, pilot=False, partial=False):
    """Keep the original game path, current image set and selected exposure inseparable."""
    doc = snapshot.read_text("utf8")
    data = doc.split('<script id="data" type="application/json">', 1)[1].split('</script>',1)[0]
    cards = json.loads(data)
    catalog = digest(data.encode())
    a.require(f"const catalog='{catalog}'" in doc, "wrong catalogue identity")
    a.require(pilot == (decisions is None), "select either an isolated pilot or a signed review")
    if not pilot:
        answers = a.load(decisions)
        a.require(answers["catalog"]==catalog and answers["total"]==len(cards), "wrong review")
        votes = answers["choices"]
        keys={i["key"] for i in cards}
        a.require(set(votes)<=keys and (partial or set(votes)==keys), "incomplete review")
    output, seen_keys = {}, set()
    seen = set()
    for i in cards:
        key, n, picks = i["key"], i["n"], i.get("picks")
        a.require(key not in seen_keys and n not in seen, "duplicate card")
        seen.add(n)
        seen_keys.add(key)
        if picks is None:
            # The left-hand reference is not an alternative. Only the newly
            # photographed right-hand item is subject to this yes/no vote.
            a.require(i.get("reference") and i.get("old") and i["old"]!=i["image"], "missing reference")
            a.require(i["sha"]==digest(base64.b64decode(i["image"],validate=True)), "changed single view")
            letters={None:i["image"]}
        else:
            a.require(i["sha"]==digest(json.dumps(picks,sort_keys=True).encode()), "changed pictures")
            letters = {p["k"]:p["image"] for p in picks}
            a.require(len(letters)==len(picks) and letters and all(letters), "duplicate or missing letters")
        if pilot:
            raw = i["image"]
            a.require(raw in letters.values(), "unknown default")
        else:
            if partial and key not in votes:
                continue
            vote = votes[key]
            a.require(vote["sha"]==i["sha"] and vote["n"]==n and vote.get("title")==i["title"],
                      "stale or mislabelled decision")
            if partial and vote["choice"] in ("","no"):
                a.require(not vote.get("pick"), "withdrawn choice carries a letter")
                continue
            a.require(vote["choice"]=="yes",f"unapproved image {n}")
            letter = vote.get("pick")
            # A damaged vote must never quietly substitute the preview for a selected image.
            a.require(letter in letters,"missing or unknown letter")
            raw = letters[letter]
        body = base64.b64decode(raw,validate=True)
        with Image.open(io.BytesIO(body),formats=["WEBP"]) as im:
            a.require(im.size==(512,512) and im.mode=="RGBA" and im.getextrema()[3]==(0,255),"invalid artwork")
        output[key] = body
    return output


def new_paths(images,analysis):
    """Keep the original inventory archive out of a trial that only adds new paths."""
    known = a.load(a.SRC/"item_icons.json")
    candidates={a.RINGS["FOLDER"]+label.lower()+".uasset" for *_,label in a.load(analysis/"routes.json")}
    a.require(all(path in known or path in candidates for path in images),"unknown picture")
    return {path:body for path,body in images.items() if path not in known}


def stage(analysis,target,extra,*,baseline=None):
    """Keep reused paths separate from new texture names, even on a mixed card set."""
    existing=a.load(analysis/"reuse.json")
    routes, images, fresh = [], {}, {}
    for owner,n,key,edid,label in a.load(analysis/"routes.json"):
        dest=existing.get(label,a.RINGS["FOLDER"]+label.lower()+".uasset")
        if label not in existing and dest not in extra:
            continue
        if label in existing:
            if baseline is not None:
                # Do not silently relocate a shared appearance while the owner
                # is deciding whether the source or its replacement is correct.
                a.require(key in baseline and dest in baseline,"incomplete baseline")
                if any(baseline[k]["choice"]!="yes" for k in (key,dest)):
                    continue
            source=a.SRC/"own_icons"/(dest[len("menus/icons/"):-7]+".webp")
            if dest not in images:
                images[dest]=digest(source.read_bytes())
        else:
            fresh[dest]=extra[dest]
            images[dest]=digest(extra[dest])
        routes.append([owner,n,key,edid,dest])
    a.require(set(fresh)==set(extra),"unknown, shared or redundant extra image")
    a.require(not target.exists(),"use an absent stage")
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        folder=Path(tmp)/"inputs"
        (folder/"item_art").mkdir(parents=True)
        for dest,body in fresh.items():
            (folder/"item_art"/(Path(dest).stem+".webp")).write_bytes(body)
        (folder/"item_art.json").write_text(json.dumps(dict(routes=routes,images=images),indent=1)+"\n","utf8")
        a.ART["sources"](folder)
        folder.rename(target)
    print("routed",len(routes),"existing",len(images)-len(fresh),"new",len(fresh),flush=True)


def compose(pack,stage):
    cat=a.load(pack/"catalog.json")
    known = a.load(a.SRC/"item_icons.json")
    destinations = set(a.load(stage/"item_art.json")["images"])
    reuse.check_pictures(pack,cat,destinations.intersection(known))
    read=lambda item:reuse.stored(pack,item)
    bodies=a.ART["apply"](cat,a.GAME,read,stage)
    reuse.build["EDITIONS"]["together"](cat)
    return cat,{digest(b):b for b in bodies}


def trial(pack,inputs,target,*,check_inputs=lambda: None):
    """Installable local trial. Verify a second build before exposing any payload."""
    a.require(not target.exists(),"existing trial")
    cat,made=compose(pack,inputs)
    a.require((cat,made)==compose(pack,inputs),"nonrepeatable trial")
    old=a.load(pack/"catalog.json")
    for before,after in zip(reuse.build["variants"](old),reuse.build["variants"](cat),strict=True):
        if before["id"]=="fixed":
            a.require(before==after and reuse.build["items"](old,before)==reuse.build["items"](cat,after),"Fixed diverged")
        else:
            a.require(after["plugins"]==before["plugins"]+[a.NAME],"load order")
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        out=Path(tmp)/"pack"
        (out/"payload").mkdir(parents=True)
        for sha,row in {r["sha256"]:r for r in cat["artifacts"].values()}.items():
            dest=out/row["source"]
            if sha in made:
                dest.write_bytes(made[sha])
            else:
                os.link(pack/row["source"],dest)
        (out/"catalog.json").write_bytes(json.dumps(cat,ensure_ascii=False,indent=1).encode())
        print(reuse.build["COMPARE"]["audit"](out)[2],flush=True)
        check_inputs()
        out.rename(target)


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("pack",type=Path)
    cli.add_argument("analysis",type=Path)
    cli.add_argument("inputs",type=Path)
    cli.add_argument("target",type=Path)
    cli.add_argument("--review",nargs=2,type=Path,action="append",default=[])
    cli.add_argument("--partial",action="store_true",help="Include only affirmative answers on independent new paths")
    cli.add_argument("--baseline",type=Path,help="Current combined gallery decisions for shared images")
    cli.add_argument("--pilot",type=Path,action="append",default=[])
    args=cli.parse_args()
    a.require(not args.pilot or not (args.partial or args.review), "never mix owner decisions with pilot choices")
    witnesses={p:digest(p.read_bytes()) for pair in args.review for p in pair}
    baseline=None
    if args.baseline:
        witnesses[args.baseline]=digest(args.baseline.read_bytes())
        baseline=a.load(args.baseline)["choices"]
    def unchanged():
        a.require(all(digest(p.read_bytes())==sha for p,sha in witnesses.items()),"review changed during build")
    additions={}
    for page,decisions in args.review+[(page,None) for page in args.pilot]:
        fresh=review(page,decisions,pilot=decisions is None,partial=args.partial)
        a.require(not additions.keys()&fresh.keys(),"duplicate inputs")
        additions.update(fresh)
    if args.pilot:
        # A separate review contains both old-path replacements and new assets.
        # A pilot checks the latter without overwriting already installed pictures.
        additions=new_paths(additions,args.analysis)
    unchanged()
    stage(args.analysis,args.inputs,additions,baseline=baseline)
    trial(args.pack,args.inputs,args.target,check_inputs=unchanged)
