"""Recover named SM6 inputs for the observed bow/water experiment, without starting the game."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import struct
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
import threading

PASSES = ('WaterRefractionCopyPS', 'WaterTileCatergorisationMarkCS',
          'WaterTileClassificationBuildListsCS', 'WaterTileVS',
          'SingleLayerWaterCompositePS', 'ReflectionTraceScreenTexturesCS', 'HZBBuildCS')


def sample_sites(disassembly, register):
    """Resolve SRV handles through SM6.6 annotations. Never infer execution from binding alone."""
    root = re.findall(r'(%\d+) = call .*?createHandleFromBinding\(i32 217, %dx.types.ResBind \{ i32 '
                      + register + ', i32 ' + register + r', i32 0, i8 0 \}', disassembly)
    if register == '0':
        root.extend(re.findall(r'(%\d+) = call .*?createHandleFromBinding\(i32 217, %dx.types.ResBind zeroinitializer,', disassembly))
    annotated = [h for ref in root for h in re.findall(
        r'(%\d+) = call .*?annotateHandle\(i32 216, %dx.types.Handle '+ref+',', disassembly)]
    return [op for h in annotated for op in re.findall(
        r'call .*?@dx.op.(sample\w*|textureLoad|textureGather\w*|bufferLoad|rawBufferLoad)\.\w+\(i32 \d+, %dx.types.Handle '+h+',',
        disassembly)]


def inspect(bytecode, compiler, work):
    target = work/f'{threading.get_ident()}.dxil'
    target.write_bytes(bytecode)
    text = subprocess.check_output([compiler, '-dumpbin', target], text=True)
    name = re.search(r'define void @(\w+)\(', text)
    if not name or name[1] not in PASSES:
        return None
    table = text.split('Resource Bindings:')[1].split('target datalayout')[0]
    bindings = re.findall(r'^; (\w+)\s+.*?\s+([tu])(\d+)\s+1\s*$', table, re.M)
    return dict(entry=name[1], sha256=hashlib.sha256(bytecode).hexdigest(),
                inputs={key: dict(register='t'+num, reads=sample_sites(text,num))
                        for key, kind, num in bindings if kind=='t'},
                outputs=[key for key, kind, num in bindings if kind=='u'])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('report', type=Path)
    parser.add_argument('--rescan', type=Path, help='Recheck the exact shader set from a prior complete scan')
    parser.add_argument('--dxc', default='C:/Program Files (x86)/Windows Kits/10/bin/10.0.22621.0/x64/dxc.exe')
    args=parser.parse_args()
    data=args.archive.read_bytes()
    rows=[]
    with tempfile.TemporaryDirectory(dir=args.report.parent) as temp:
        offsets=[m.start() for m in re.finditer(b'DXBC',data)]
        def decode(pair):
            i,start=pair
            if start+32>len(data):
                return None
            size=struct.unpack_from('<I',data,start+24)[0]
            if not 32<=size<=len(data)-start:
                return None
            row=inspect(data[start:start+size],args.dxc,Path(temp))
            if row:
                row.update(index=i,offset=start)
            return row
        indices=range(len(offsets))
        if args.rescan:
            known=json.loads(args.rescan.read_bytes())
            if known['archive']!=hashlib.sha256(data).hexdigest():
                raise ValueError('Changed archive requires a full scan')
            indices=[row['index'] for row in known['shaders']]
        with ThreadPoolExecutor(max_workers=4) as pool:
            rows=[row for row in pool.map(decode,((i,offsets[i]) for i in indices)) if row]
        if args.rescan:
            assert [(r['entry'],r['sha256']) for r in rows]==[(r['entry'],r['sha256']) for r in known['shaders']]
    assert set(r['entry'] for r in rows)==set(PASSES)
    for row in rows:
        if row['entry']=='WaterRefractionCopyPS':
            assert all(v['reads'] for v in row['inputs'].values()),row
        if row['entry']=='SingleLayerWaterCompositePS':
            for key in ['ScreenSpaceReflectionsTexture','SceneNoWaterDepthTexture','SceneDepthTexture']:
                assert row['inputs'][key]['reads'],(row['index'],key)
        if row['entry']=='ReflectionTraceScreenTexturesCS':
            for key in ['ClosestHZBTexture','PrevSceneColorTexture','SceneDepthTexture']:
                assert row['inputs'][key]['reads'],(row['index'],key)
        print(row['index'],row['entry'],row['sha256'][:12])
    args.report.write_text(json.dumps(dict(archive=hashlib.sha256(data).hexdigest(),
        evidence='Static reads only. No event order or live resource identity.',shaders=rows),indent=2),encoding='utf8')


if __name__=='__main__':
    main()
