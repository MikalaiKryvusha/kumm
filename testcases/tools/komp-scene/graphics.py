"""Prepare plan 85's static scenes in a working copy of LTSharpe's 2.0.1 benchmark kit.
Takes the kit and a clean source checkout. The CVar readback is outside the measurement.
Run only on the full KOMP development stand with OBSE and the profile mod staging adapter.
"""
from pathlib import Path
import json
import sys

kit, upstream = map(Path, sys.argv[1:])
scenarios = upstream / "bench/scenarios"


def read(name):
    return json.loads((scenarios / (name + ".json")).read_text(encoding="utf-8-sig"))


# Camera anchors from LTSharpe/OblivionRemasteredPerformanceFix v2.0.1, bench/scenarios (MIT).
locations = [
    ("panorama", "water-visual", "niben-above", "Clear"),
    ("forest", "leyawiin-forest", "doublecross-forest", "Rain"),
    ("marsh", "blackwood", "blackwood-south", "Fog"),
    ("mountains", "actors", "bruma-south-field", "Snow"),
    ("city", "cheydinhal", "canal", "Cloudy"),
]
variants = {
    "A": {},
    "B": {"r.EyeAdaptation.ExponentialTransitionDistance": 1.5, "r.EyeAdaptation.LensAttenuation": 0.78,
          "r.EyeAdaptation.MethodOverride": -1, "r.SkylightIntensityMultiplier": 1,
          "r.Lumen.SampleFog": 0, "r.VolumetricFog.Emissive": 1},
    "C": {"r.Color.Mid": 0.55, "r.EyeAdaptation.ExponentialTransitionDistance": 4.2,
          "r.EyeAdaptation.LensAttenuation": 0.86, "r.SkylightIntensityMultiplier": 0.7,
          "r.NGX.DLSS.AutoExposure": 1, "r.VolumetricFog.Emissive": 0},
    "D": {"r.EyeAdaptation.MethodOverride": 2, "r.NGX.DLSS.AutoExposure": 1,
          "r.Lumen.SampleFog": 1, "r.VolumetricFog.Emissive": 0},
}
doc = read("world")
doc.update(name="komp040", description="KOMP 0.4.0, plan 85", places={}, scenes=[])
doc["weathers"].update(read("actors")["weathers"])
doc["defaults"].update(hour=15, timescale=0, settle=8, measure=12)
doc["kompKeys"] = sorted(set().union(*variants.values(), {"r.LightMaxDrawDistanceScale"}))
for idx, (name, source, place, weather) in enumerate(locations):
    doc["places"][name] = read(source)["places"][place]
    # Rotate the first preset to distribute the effects of scene loading.
    order = ("ABCD", "BCDA", "CDAB", "DABC", "ABCD")[idx]
    for i, variant in enumerate(order + order[::-1]):
        doc["scenes"].append(dict(id=name+"-"+variant+str(1+i//4), type="static", at=name,
                                  weather=weather, hour=15, timescale=0, settle=24 if i == 0 else 7,
                                  preset={**variants[variant], "r.LightMaxDrawDistanceScale": 3,
                                          "r.RayTracing.Culling.Radius": 40000}))
(kit / "bench/scenarios/komp040.json").write_text(json.dumps(doc, indent=2), encoding="utf-8")
path = kit / "tools/Run-Benchmark.ps1"
script = path.read_text(encoding="utf-8-sig")
anchor = '                    Move-To $scene.at; Set-Conditions $scene\n                    $spawn ='
insertion = Path(__file__).with_name("graphics.ps1").read_text(encoding="utf-8")
if "# KOMP scene settings" not in script:
    if script.count(anchor) != 1:
        raise RuntimeError("Unexpected kit version or layout")
    script = script.replace(anchor, anchor.split("\n")[0] + "\n" + insertion + "\n                    $spawn =")
    path.write_text(script, encoding="utf-8-sig")
print(len(doc["scenes"]), "scenes in", kit)
