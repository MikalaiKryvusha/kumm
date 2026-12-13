"""A successful runner exit does not imply the player traversed the route."""
import json,re,sys
from pathlib import Path
w=Path(__file__).resolve().parents[2]/'.work/komp_research'
def completed(label):
    log=(w/(label+'.log')).read_text('utf8',errors='replace')
    path=next((w/'smoke/captures/bench').glob('*-'+label))
    result=json.loads((path/'result.json').read_text('utf-8-sig'))
    if result["label"]!=label or result["restarts"]!=0 or 'BENCH-RESULT ok '+label+' ' not in log:
        return False
    matches=re.findall(r'walk=done reason=(\w+) waypoint=(\d+)/(\d+) secs=([\d.]+) dist=(\d+)',json.dumps(result))
    if len(matches)!=1:return False
    reason,hit,end,sec,dist=matches[0]
    print(label,reason,hit,end,sec,dist)
    return (reason=='arrived' and hit==end=='42' and float(sec)>=120 and int(dist)>57000 and
            'config files restored' in log and 'save guard: restored' in log)

if __name__=="__main__":
    if len(sys.argv)>1:
        for label in sys.argv[1:]:
            if not completed(label):raise SystemExit(f"Not a complete pass: {label}")
    else:
        for label,expected in [('plan96walk',False),('plan96walkB',False),('plan96walkC',True),('plan96walkD',True)]:
            if completed(label)!=expected:raise SystemExit(label)
    print("PASS")
