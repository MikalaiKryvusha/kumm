"""Mark or release the current first-person models for KrinikOblivionSSRFix on the KOMP developer stand.

Usage from KUMM: python -B -I -X utf8 testcases/tools/komp-scene/ssr_mark.py on|off|peek
One reserved stencil value for every model. The live action file is staged for one request and restored at once.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import scene
from tag_capture import replace

MARKER = 243
ACTION = '''
actions.watermark=function(mode)
    local pc=controller()
    if pc.POV~=0 then return "refused third person" end
    local collect=(function()
%s
    end)()
    local list,why=collect(pc:K2_GetPawn(),true)
    if not list then return "refused "..why end
    local rows={}
    for _,c in ipairs(list) do
        local ours=c.CustomDepthStencilValue==%d
        if mode=="on" and not ours then
            if c.bRenderCustomDepth or c.CustomDepthStencilValue~=0 then return "refused in use "..c:GetFName():ToString() end
            c:SetCustomDepthStencilValue(%d)
            c:SetRenderCustomDepth(true)
        elseif mode=="off" and ours then
            c:SetRenderCustomDepth(false)
            c:SetCustomDepthStencilValue(0)
        end
        rows[#rows+1]=c:GetOwner():GetFName():ToString().."/"..c:GetFName():ToString().."="..c.CustomDepthStencilValue.."/"..tostring(c.bRenderCustomDepth)
    end
    return "done "..#rows.." | "..table.concat(rows," | ")
end
return actions
'''


def request(mode):
    if mode not in ('on', 'off', 'peek'):
        raise ValueError(mode)
    script = scene.SCRIPTS / 'actions.lua'
    old = script.read_bytes()
    body = old.rstrip()
    if not body.endswith(b'return actions') or b'actions.watermark=' in old:
        raise ValueError('unexpected KompScene action file')
    collect = (scene.SCRIPTS.parents[1] / 'KrinikOblivionTweaks/Scripts/KrinikPlayerMeshes.lua').read_text('utf8')
    staged = body[:-len(b'return actions')] + (ACTION % (collect, MARKER, MARKER)).encode()
    replace(script, old, staged)
    try:
        reply = scene.send("watermark", mode).strip()
    finally:
        replace(script, staged, old)
    if not reply.startswith('OK done '):
        raise RuntimeError(reply)
    values = [part.rsplit('=', 1)[1] for part in reply.split(' | ')[1:]]
    want = {'on': f'{MARKER}/true', 'off': '0/false'}.get(mode)
    if want and any(v != want for v in values):
        raise RuntimeError('state not applied: ' + reply)
    return reply


if __name__ == '__main__':
    print(request(sys.argv[1]))
