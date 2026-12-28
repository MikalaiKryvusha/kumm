// Run the actual client commands against an isolated copy of the active manual.
import assert from 'node:assert/strict';
import { spawn, spawnSync } from 'node:child_process';
import { copyFileSync, mkdirSync, mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('../../', import.meta.url));
const copy = mkdtempSync(join(root, '.work/film-hook-'));
const manual = 'manuals/cinematography/SHOOT.md';
const hook = 'tools/hooks/film-manual.mjs';
for (const dir of ['manuals/cinematography', 'tools/hooks', '.kaif', 'nested']) mkdirSync(join(copy, dir), {recursive:true});
for (const f of [hook, manual]) copyFileSync(join(root, f), join(copy, f));
writeFileSync(join(copy, '.kaif/kaif.json'), '{}');
const read = file => readFileSync(file, 'utf8').replace(/^\uFEFF/, '');
const text = read(join(copy,manual)).trim();
const env = {...process.env, CLAUDE_PROJECT_DIR:copy, CODEX_THREAD_ID:'', CLAUDE_CODE_SESSION_ID:''};
const options = {cwd:join(copy,'nested'),encoding:'utf8',env,windowsHide:true};
const decode = output => output ? JSON.parse(output).hookSpecificOutput : null;

function run(args, input, cwd=options.cwd) {
    const p = spawnSync(process.execPath,args,{...options,cwd,input});
    assert.equal(p.status,0,p.stderr || p.error?.message);
    return p.stdout;
}

function race(args,input) {
    return new Promise((resolve,reject)=>{
        const child=spawn(process.execPath,args,options);
        let s='';
        child.stdout.on('data',d=>s+=d);
        child.on('error',reject);
        child.on('close',code=>code===0?resolve(decode(s)):reject(Error(String(code))));
        child.stdin.end(input);
    });
}

for (const client of ['claude','codex']) {
    const config=JSON.parse(read(join(root,client==='claude'?'.claude/settings.json':'.codex/hooks.json')));
    const argsFor = event => {
        const rows=config.hooks[event].filter(row=>!row.matcher || row.matcher==='*').flatMap(row=>row.hooks)
            .filter(row=>JSON.stringify(row).includes('film-manual.mjs'));
        assert.equal(rows.length,1,client+' '+event);
        const row=rows[0];
        if (client==='claude') {
            assert.equal(row.command,'node');
            return row.args.map(a=>a.replace('$'+'{CLAUDE_PROJECT_DIR}',copy));
        }
        const m=row.command.match(/^node -e "(.+)"$/);
        assert.ok(m);
        return ['-e',m[1]];
    };
    const promptArgs=argsFor('UserPromptSubmit'), preArgs=argsFor('PreToolUse');
    const base={session_id:client,hook_event_name:'PreToolUse',tool_name:client==='claude'?'Bash':'exec_command'};
    const input=(cmd,extra={})=>JSON.stringify({...base,tool_input:client==='claude'?{command:cmd}:{cmd},...extra});
    const pre=(cmd,extra)=>decode(run(preArgs,input(cmd,extra)));
    const prompt=phrase=>decode(run(promptArgs,JSON.stringify({...base,hook_event_name:'UserPromptSubmit',prompt:phrase})));
    const readGuide=denial=>{
        assert.equal(denial.permissionDecision,'deny');
        const match=denial.permissionDecisionReason.match(/node (tools\/hooks\/film-manual.mjs) --read ([a-f0-9]{64})/);
        assert.ok(match);
        assert.equal(pre(match[0]),null);
        assert.equal(run([match[1],'--read',match[2]],'',copy).trim(),read(join(copy,manual)).trim());
    };
    writeFileSync(join(copy,manual),text);
    for(const msg of ['Сними три медленных пролёта и склей в гиф','Make a cinematic trailer','Пересними красивое видео']){
        const r=prompt(msg);
        assert.equal(r.hookEventName,'UserPromptSubmit');
        assert.ok(r.additionalContext.includes(text));
    }
    assert.equal(prompt('Почини установщик'),null);
    // Exercise gameplay separately from the permission check for a promotional take.
    const advisory=(cmd,pattern)=>{
        const reply=pre(cmd);
        assert.ok(reply?.additionalContext,client+' missing gameplay reminder: '+cmd);
        assert.equal(reply.hookEventName,'PreToolUse');
        assert.equal(reply.permissionDecision,undefined);
        assert.match(reply.additionalContext,pattern);
        assert.match(reply.additionalContext,/релиз|выпуск/iu);
    };
    const start='python -B -u -X utf8 D:/work/ai_sandbox/KUMM/.work/coord33/magic34.py start d1334shift35i';
    const exitRequest=`jobs=json.loads(r'''[["end",[],""]]''')`;
    advisory(start,/пункт/iu);
    advisory('python .work/coord99/next_scout.py start newhero',/пункт/iu);
    advisory(String.raw`$env:TEMP='D:\scratch'; & python.exe -B ".work\coord33\d1334shift35g.py" start d1334shift35g`,/пункт/iu);
    advisory('powershell.exe -File testcases/tools/komp_run.ps1 -Name trial -Who kumm-pack15',/пункт/iu);
    advisory('python .work/pack15/stand.py open d13 trial ru',/пункт/iu);
    advisory('python testcases/tools/komp_sliders8.py close who name',/кадр/iu);
    advisory('python testcases/tools/komp-scene/scene.py kcscmd "coc Vilverin"',/кадр/iu);
    advisory(exitRequest,/кадр/iu);
    advisory(`jobs=json.loads(r'''[["send",["kcscmd","cow Tamriel 6 8"],"OK submitted"]]''')`,/кадр/iu);
    advisory(`jobs=json.loads(r'''[["view",[],""]]''')`,/кадр/iu);
    advisory(`jobs=json.loads(r'''[["lua",["return \\"ok\\"",""],""],["still",[],""]]''')`,/кадр/iu);
    for (const cmd of ['Get-Content .work/coord33/magic34.py','python unrelated.py start demo',
        'python .work/coord33/magic34.py cleanup d1334shift35i',start+' --dry-run',
        'python testcases/tools/komp_hidden.py --join kumm-pack15 log python check.py',
        'python testcases/tools/test_komp_live.py','git diff -- testcases/tools/komp_run.ps1',
        'powershell -File testcases/tools/komp_saves_back.ps1 -Run prior -Apply',
        'python .work/coord33/generate.py', 'python testcases/tools/komp-scene/scene.py status',
        'echo "python .work/coord33/magic34.py start trial"']) assert.equal(pre(cmd),null,cmd);
    const shoot='$env:TEMP="D:/tmp"; python -B testcases/tools/komp_hidden.py --join who log python -B .work/coord12/cinema.py art12d';
    readGuide(pre(shoot));
    advisory(start,/пункт/iu);
    assert.equal(pre(shoot,{session_id:'other'}).permissionDecision,'deny');
    assert.equal(pre(shoot,{agent_id:'other'}).permissionDecision,'deny');
    assert.equal(pre(shoot),null);
    readGuide(pre(shoot));
    const claims=await Promise.all([race(preArgs,input(shoot)),race(preArgs,input(shoot))]);
    assert.equal(claims.filter(x=>x===null).length,1);
    readGuide(pre(shoot));
    prompt('Сними другой ролик');
    readGuide(pre(shoot));
    writeFileSync(join(copy,manual),text+'\nNew instructions.');
    readGuide(pre(shoot));
    assert.equal(pre(shoot),null);
    for(const cmd of ['python testcases/tools/komp_film047.py film coach who','python .work/coord12/cinema.py art12d',
        'node record_video.mjs','ffmpeg -i take.mp4 -loop 0 final.gif','python tools/komp_showcase.py --kit game',
        'python .work/coord12/session12.py sprint show12b','python bruma_flythrough.py','blender -b short.blend -a',
        'python render.py | ffmpeg -i - "D:/clip folder/out.mp4"']){
        assert.equal(pre(cmd).permissionDecision,'deny',cmd);
    }
    for(const cmd of ['Get-Content .work/coord12/cinema.py','git diff -- film.py','python test_sprint_film.py',
        'python testcases/tools/komp_film047.py list','python tools/komp_showcase.py --help','python .work/coord12/walk.py art12d check',
        'ffmpeg -i take.mp4 -frames:v 1 still.png','ffprobe -show_streams take.mp4','node tools/icon_review.mjs',
        'python session12.py close art12d','ffmpeg -i "D:/clip folder/take.mp4"','python cinema.py --dry-run',
        'python testcases/tools/komp_sliders8.py list']){
        assert.equal(pre(cmd),null,cmd);
    }
    assert.ok(pre('',{tool_name:'Write',tool_input:{file_path:'tools/cinema.py'}}).additionalContext.includes(text));
    assert.equal(pre('',{tool_name:'mcp__camera__record_video'}).permissionDecision,'deny');
    assert.ok(pre(shoot,{session_id:''}).additionalContext.includes(text));
    writeFileSync(join(copy,manual),'');
    advisory(exitRequest,/кадр/iu);
    assert.equal(pre(shoot).permissionDecision,'deny');
    writeFileSync(join(copy,manual),text);
    readGuide(pre(shoot));
    assert.equal(pre(shoot),null);
    console.log(client,'registered prompt, reader, capture, isolation, race, stale guide, gameplay selection, non-capture, retry passed');
}
