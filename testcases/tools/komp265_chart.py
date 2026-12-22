"""Rebuild the owner comparison from four same-session KDT files and a marker reference."""
from pathlib import Path
import sys
import json
import re

root=Path(__file__).resolve().parents[2]
project=root.parent/'OblivionRemastered'
sys.path.insert(0,str(project/'github/mods/KrinikOblivionDevTools'))
from water import check
from report import submitted
from correlate import slice_of

def compile_data(folder):
    names=json.loads((folder/'shaders.json').read_bytes())
    marked,base=submitted((folder/'final_tag.kdt').read_bytes(),names)
    tags=(folder/'final_tag.tags').read_text('utf8')
    expected={'First Person Skeletal Mesh':221,'Gauntlets':222,'Cuirass':223,'Iron_Bow':224}
    for kind,tag in expected.items():
        assert any(kind in part and part.endswith(f'={tag}/true') for part in tags.split(' | '))
    out={tag:{} for tag in expected.values()}
    for name,key in [('final_free','view'),('checked_block','resources_block'),
                     ('checked_tag','resources_tag'),('checked_rest','resources_rest')]:
        rows,stats=submitted((folder/(name+'.kdt')).read_bytes(),names)
        assert stats['session']==base['session'] and stats['pid']==base['pid']
        assert not stats['view_misses'] and not base['view_misses']
        for tag in out:
            slices={slice_of(r) for r in marked if r['kind']=='indexed' and r['stencil']==tag
                    and r['colors']==0 and r['depth_write'] and r['depth_test']}
            points=check(rows,slices)
            out[tag][key]=[[row[x] for x in ('mesh_depth','closest_hzb','mesh_color','water_tiles','trace',
                            'refraction','water_trace','composite','copy_to_history')] for row in points]
            print(tag,name,len(points),out[tag][key][0])
    return out

if __name__=='__main__':
    output=project/'releases/0.5.0/comparison/devtools265/index.html'
    code=compile_data(Path(sys.argv[1]))
    count=sum(map(len,code[224].values()))
    assert all(sum(map(len,entry.values()))==count for entry in code.values())
    body=output.read_text('utf8')
    assert body.count('const data=')==1
    body=re.sub(r'const data=.*?;\n', 'const data='+json.dumps(code,separators=(',',':'))+';\n', body)
    body=re.sub(r'записи дали \d+ полных','записи дали '+str(count)+' полных',body)
    output.write_text(body,encoding='utf8')
