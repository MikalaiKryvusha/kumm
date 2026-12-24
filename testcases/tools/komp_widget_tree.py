"""The widget tree of a blueprint from the JSON of UAssetGUI: komp_widget_tree.py <file.json>. Name, class, visibility, opacity, colours that are set. Read the page of graphics on 24 December 2026, plan 166."""
import json
import sys

d = json.load(open(sys.argv[1], encoding="utf-8-sig"))
ex, im = d["Exports"], d["Imports"]


def name(i):
    return ex[i - 1]["ObjectName"] if i > 0 else im[-i - 1]["ObjectName"] if i < 0 else "-"


def props(e):
    return {p["Name"]: p for p in e.get("Data", []) if isinstance(p, dict) and "Name" in p}


def short(v):
    if isinstance(v, dict):
        if set("RGBA") <= set(v):
            return "(" + " ".join(f"{float(v[c]):.2f}" for c in "RGBA") + ")"
        if "Value" in v:
            return (v.get("Name") or "") + "=" + short(v["Value"]) if v.get("Name") else short(v["Value"])
        return ""
    if isinstance(v, list):
        return "{" + " ".join(x for x in map(short, v) if x)[:160] + "}"
    return str(v)


def walk(i, depth):
    e = ex[i - 1]
    p = props(e)
    extra = [f"{k}={short(p[k].get('Value'))}" for k in ("Visibility", "RenderOpacity", "BlurStrength", "ColorAndOpacity", "BrushColor", "Background", "Brush") if k in p]
    cls = name(e["ClassIndex"])
    print("  " * depth + e["ObjectName"], "·", cls, *extra)
    for s in (p.get("Slots") or {}).get("Value") or []:
        q = props(ex[s["Value"] - 1])
        c = q.get("Content")
        if c and c["Value"] > 0:
            walk(c["Value"], depth + 1)


for n, e in enumerate(ex):
    if e["ObjectName"] == "WidgetTree":
        r = props(e).get("RootWidget")
        if r and r["Value"] > 0 and "GeneratedClass" not in str(e.get("OuterIndex")):
            print("== tree of", name(e["OuterIndex"]))
            walk(r["Value"], 0)
