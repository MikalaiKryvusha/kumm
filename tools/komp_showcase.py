"""Run one LTSharpe Showcase with the KUMM in-world warm-up. See house rule 7."""
import argparse
import json
import math
import os
from pathlib import Path
import re
import subprocess
import time

MIN_HOLD = 30
NAME = 'komp_showcase'
PACE = 'komp_pace'
ROUTE = 'rumare-loop-flight'


def prepare(kit):
    """The vendor's scene-level settle overrides its defaults and can reset on kit updates."""
    directory = kit / 'bench/scenarios'
    original = directory / 'showcase.json'
    data = json.loads(original.read_text('utf-8-sig'))
    if data.get('include') or len(data['scenes']) != 1:
        raise ValueError('Review the changed showcase layout')
    scene = data['scenes'][0]
    if scene['id'] != ROUTE or scene['type'] != 'fly' or not scene['path']:
        raise ValueError('Unexpected flight')
    if re.search(r'\bhold\s*=', scene.get('flyopt', ''), re.I):
        raise ValueError('Conflicting hold option')
    current = float(scene.get('settle', data['defaults']['settle']))
    if not math.isfinite(current) or current < 0:
        raise ValueError('Invalid settle time')
    scene['settle'] = max(current, MIN_HOLD)
    data['name'] = NAME
    target = directory / (NAME + '.json')
    if target.exists() and json.loads(target.read_text('utf-8-sig')).get('name') != NAME:
        raise ValueError('Unrecognized project scenario')
    target.write_text(json.dumps(data, ensure_ascii=True, indent=2), encoding='ascii')
    if json.loads(target.read_bytes()) != data:
        raise ValueError('Scenario readback mismatch')
    print(f'{target.name}: {ROUTE}, stationary hold {scene["settle"]} s', flush=True)


def pace(kit, speed, first, last):
    """A piece of the flight at another speed, a hero runs about 340 units a second. The scene keeps its id, so every judge of a flight reads it."""
    directory = kit / 'bench/scenarios'
    data = json.loads((directory / (NAME + '.json')).read_text('utf-8-sig'))
    scene = data['scenes'][0]
    path = [[*p[:4], speed] for p in scene['path'][first:last + 1]]
    if scene['id'] != ROUTE or len(path) < 2 or not 100 <= speed <= 3000:
        raise ValueError('No such piece of the flight')
    scene.update(path=path, speed=speed)
    data.update(name=PACE, description=f'{ROUTE}, points {first} to {last} at {speed} units a second')
    data.pop('music', None)
    (directory / (PACE + '.json')).write_text(json.dumps(data, ensure_ascii=True, indent=2), encoding='ascii')
    length = sum(math.dist(a[:3], b[:3]) for a, b in zip(path, path[1:]))
    print(f'{PACE}.json: {length:.0f} units, {length / speed:.0f} s', flush=True)


def check(log):
    """Use the game clock and the camera positions, not the runner's shader wait."""
    text = log.read_text('utf-8-sig', errors='replace')
    events = list(re.finditer(r'^([\d.]+) EV fly=(lifted|start|done)\b(.*)$', text, re.M))
    if [m[2] for m in events] != ['lifted', 'start', 'done']:
        raise ValueError('Expected exactly one complete flight in the log')
    lifted, start, done = events
    delay = float(start[1]) - float(lifted[1])
    hold = float(re.search(r'\bhold=([\d.]+)', start[3])[1])
    begin = re.search(r'\bfrom=([^ ]+)', lifted[3])[1].strip()
    end = re.search(r'\bpos=([^ ]+)', start[3])[1].strip()
    print(f'hold={hold}s elapsed={delay:.3f}s from={begin} to={end}', flush=True)
    # The positions are rounded to whole units: 706 and 705 on 27 December 2026 were one place.
    moved = max(abs(float(a) - float(b)) for a, b in zip(begin.split(','), end.split(',')))
    if hold < MIN_HOLD or delay < MIN_HOLD or moved > 2 or 'reason=arrived' not in done[3]:
        raise ValueError('Invalid static warm-up or incomplete route')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kit', type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--prepare', action='store_true')
    mode.add_argument('--check', type=Path)
    mode.add_argument('--run', metavar='LABEL')
    mode.add_argument('--pace', nargs=3, type=int, metavar=('SPEED', 'FIRST', 'LAST'))
    args = parser.parse_args()
    kit = args.kit.resolve()
    if args.pace:
        pace(kit, *args.pace)
        return
    if args.check:
        check(args.check)
        return
    prepare(kit)
    if not args.run:
        return
    if not re.fullmatch('[a-zA-Z0-9_]+', args.run):
        parser.error('Invalid run label')
    game = Path(os.environ['OBLIVION_GAME_DIR'])
    receipt = json.loads((game / '.komp/installation.json').read_text('utf-8-sig'))
    if receipt['profile'] != os.environ.get('KOMP_PROFILE'):
        parser.error('Set KOMP_PROFILE to the checked installation')
    # Windows PowerShell must discover its own Get-FileHash, even under a PowerShell 7 parent.
    env = os.environ.copy()
    env.pop('PSMODULEPATH', None)
    started = time.time()
    subprocess.run(['powershell.exe', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File',
                    kit / 'tools/Run-Benchmark.ps1', '-Scenario', NAME, '-Profile', 'own',
                    '-Pass', 'perf', '-Runs', '1', '-Session', 'fresh', '-MenuPsoWait',
                    '-Label', args.run], cwd=kit, env=env, check=True)
    log = kit / 'run/bench.log'
    if log.stat().st_mtime < started:
        raise ValueError('Missing current run log')
    check(log)
    reports = [p for p in (kit / 'captures/bench').glob('*-' + args.run + '/report.md')
               if p.stat().st_mtime >= started]
    if len(reports) != 1:
        raise ValueError('Missing or ambiguous report')
    print(reports[0], flush=True)
    if 'not comparable' in reports[0].read_text('utf-8-sig').lower():
        raise ValueError('Runner marked the measurement not comparable')


if __name__ == '__main__':
    main()
