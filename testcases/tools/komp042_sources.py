"""Exercise the actual publisher plan against the two published inventories, without game writes."""
from pathlib import Path
import copy, json, runpy, hashlib
K = Path(__file__).resolve().parents[2]
work = K / ".work/komp041/_work"
before = work / "rc041/manifest-040-public.json"
after = work / "full05/delivery/manifest.json"
pack = K / ".work/komp042/github/pack"
api = runpy.run_path(str(pack / "cumulative.py"))
raw = before.read_bytes()
target = json.loads(after.read_bytes())
plan = api["plan"](raw, target)
assert plan["format"] == 2 and plan["base"]["tag"] == "v0.4.0"
base = set(plan["base"]["assets"])
assert len(base) == 93
budget = runpy.run_path(str(K / ".work/komp042/tools/pack041/transfer_budget.py"))["budget"]
profiles = budget(after.parent.parent / target["root"], plan)
assert len(profiles) == 9
for key, units in profiles.items():
    cold = sum(v[0] for v in units.values()) + after.stat().st_size
    inherited = sum(v[0] for k,v in units.items() if k in base)
    print(key, cold, inherited, cold-inherited)
    if key == 'all':
        assert inherited == 7616762890 and cold-inherited == 61804252
assert api["plan"](raw, target) == plan and "base" not in target
for wrong in ["0.4.1", "0.5.0", "0.3.0"]:
    old=json.loads(raw)
    old.update(version=wrong,tag="v"+wrong)
    try: api["plan"](json.dumps(old).encode(),target)
    except ValueError: pass
    else: raise AssertionError(wrong)
for mode in ('empty','case','missing-catalog'):
    bad=copy.deepcopy(target)
    if mode=='empty':bad['files']=[]
    if mode=='case':bad['files'].append(dict(bad['files'][-1],path=bad['files'][-1]['path'].upper()))
    if mode=='missing-catalog':bad['files']=[e for e in bad['files'] if e['path']!='catalog.json']
    try:api['plan'](raw,bad)
    except ValueError:pass
    else:raise AssertionError(mode)
print('PASS replay, retry, wrong base, previous patch, wrong series, empty, collision, missing catalog')
