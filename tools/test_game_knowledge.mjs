// [TESTED: 2026-12-30 · testcases/reports/2026-12-30_game_knowledge.md] Real launchers, isolated notes.
import assert from 'node:assert/strict';
import { randomUUID } from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { appendFileSync, copyFileSync, mkdirSync, mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('../', import.meta.url));
const script = '.kaif/hooks/work-area-knowledge.mjs';
const marker = '.kaif/kaif.json';
const read = path => readFileSync(join(root, path), 'utf8');
const config = JSON.parse(read(marker));
for (const name of ['game-knowledge','game-automation']) {
    const skill = name + '/SKILL.md';
    for (const d of ['.agents', '.claude', '.cline', '.grok']) {
        assert.equal(read(d + '/skills/' + skill), read('.kaif/skills-canonical/' + skill));
    }
}
mkdirSync(join(root, '.work/tmp'), {recursive:true});
const cwd = mkdtempSync(join(root, '.work/tmp/game_notes_'));
try {
    mkdirSync(join(cwd, '.kaif/hooks'), {recursive:true});
    for (const f of [script, marker, 'tools/hooks/philosophy-moment.mjs', 'tools/hooks/coordinator-work.mjs',
        'tools/team-board.mjs','.claude/auto-relay/next-chat.mjs', ...Object.values(config.workAreas).map(v=>v.notes)]) {
        const path = join(cwd, f);
        mkdirSync(join(path, '..'), {recursive:true});
        copyFileSync(join(root, f), path);
    }
    for (const client of ['.codex/hooks.json', '.claude/settings.json']) {
        const session = randomUUID();
        const hooks = JSON.parse(read(client)).hooks;
        const launch = (phase, path=script) => {
            const routes = hooks[phase].flatMap(group=>group.hooks).filter(h=>JSON.stringify(h).includes(path));
            assert.equal(routes.length, 1, phase);
            const h=routes[0];
            return h.args?.map(s=>s.replace('${CLAUDE_PROJECT_DIR}',cwd)) ?? ['-e',h.command.match(/^node -e "(.+)"$/)[1]];
        };
        for (const phase of ['SessionStart','UserPromptSubmit','PreToolUse','PostToolUse','SubagentStop','Stop']) launch(phase);
        const run = (args, input, ok=true) => {
            const result=spawnSync(process.execPath,args,{cwd,input,encoding:'utf8',windowsHide:true,
                env:{...process.env,CODEX_THREAD_ID:session,CLAUDE_PROJECT_DIR:cwd,CLAUDE_CODE_SESSION_ID:session}});
            assert.equal(result.status===0,ok,result.stderr || result.stdout);
            return result.stdout.trim();
        };
        const probe='python -B -X utf8 testcases/tools/komp-scene/scene.py status';
        const event = (phase,cmd=probe,extra={}) => {
            const shell=client.includes('codex') ? {tool_name:'exec_command',tool_input:{cmd}} :
                {tool_name:'PowerShell',tool_input:{command:cmd}};
            const raw=run(launch(phase),JSON.stringify({hook_event_name:phase,session_id:session,cwd,...shell,...extra}));
            const out=JSON.parse(raw || '{}');
            assert(!out.systemMessage,out.systemMessage);
            return out;
        };
        const denied = (cmd,extra) => event('PreToolUse',cmd,extra).hookSpecificOutput?.permissionDecision==='deny';
        const areaCommand=(area,action,words,ok)=>{
            let part=run([script,action,area,...(words?[words]:[])],undefined,ok);
            let result=part;
            // The reader issues a token for every continuation and a final confirmation.
            for(let i=0; action==='read' && /(?:Confirm|Continue) reading: node /.test(part); i++){
                assert(i<100,'reader did not finish');
                if(area==='oblivion') assert(denied(probe),'partial read was accepted');
                const token=part.match(/--session "[^"]+" ([a-f0-9]+)$/);
                assert(token,'missing continuation');
                part=run([script,action,area,'--session',session,token[1]]);
                result+='\n'+part;
            }
            return result;
        };
        const cli=(...args)=>areaCommand('oblivion',...args);
        for (const cmd of [probe,probe.replaceAll('/','\\'),'pwsh -File .work/coord45/start.ps1',
            'python .work/coord45/drinks45/desk45.py capture','bash ConanExiles/_config/pult.sh scan']) {
            assert(denied(cmd),cmd);
        }
        assert(denied('',{tool_name:'apply_patch',tool_input:'*** Update File: testcases/tools/komp_sky.py'}));
        for (const cmd of ['git status','Get-Content testcases/tools/komp_sky.py',
            'python .work/coord45/drinks45/desk45.py post name','python testcases/tools/komp_settings_backup.py verify',
            'python testcases/tools/komp-scene/scene.py quit','python .work/coord43/stand_route44.py cleanup name']) {
            assert(!denied(cmd),cmd);
        }
        assert.match(cli('read'),/MSPR/);
        assert(!denied(probe));
        const reminder='tools/hooks/philosophy-moment.mjs';
        const hint=prompt=>run(launch('UserPromptSubmit',reminder), JSON.stringify({
            hook_event_name:'UserPromptSubmit',session_id:session,cwd,prompt
        }));
        assert.match(hint('Проверить в игре замок через OpenCV'),/game-automation/);
        assert(!hint('Перевести текст').includes('game-automation'));
        const route='python -B -I testcases/tools/komp-scene/test_game_route.py';
        const visual='& $cv -B -I testcases/tools/komp-scene/test_visual_parts.py';
        const edit={tool_name:'apply_patch',tool_input:'*** Update File: testcases/tools/komp-scene/target_state.lua'};
        for(const command of [route,visual,route.replaceAll('/','\\'),'python .work/coord45/npc45/release/compare325.py read run',
            'python route_fixed.py reserve run', 'python test_route_fixed.py start run',
            'python route_stand.py bind run', 'python test_visual_evidence.py', 'python visual_catalog.py build',
            'python guild_route.py', 'python route_timing.py log','python route_agni.py state',
            'python route_load.py labels', 'python feedback_archive.py input.zip',
            'python launch20.py check', 'python test_visual_series.py',
            'python -B -I -X utf8 "$p/launch20.py" launch $run',
            "python 'testcases/tools/komp-pair47/launch20.py' approve run A",
            'python -B -I "$p/launch20.py" second $run $reviewedDigest',
            'python -B -I "$p/solo47.py" --operator $run B3',
            'python -B -I "$src/route_stand.py" bind run ru', 'python route_agni_start.py run',
            'python route_chapel.py state run', 'python agni_frames.py opening ru', 'python watch47.py --operator run']) {
            assert(denied(command),command);
        }
        assert(denied('',edit));
        for(const command of ['python .work/coord39/pair.py cleanup run','python .work/coord45/drinks45/stack19.py post run',
            'python route_fixed.py exit run', 'python route_stand.py post run','python route_exit.py exit run','python launch20.py cleanup run',
            'python -B -I -X utf8 "$p/launch20.py" cleanup $run',
            'python -B -I "$src/route_exit.py" exit $run ru', 'python "$src/route_stand.py" post $run',
            'python testcases/tools/komp-scene/scene.py quit','Get-Content testcases/tools/komp-scene/game_route.py']) {
            assert(!denied(command),command);
        }
        const auto=(...args)=>areaCommand('automation',...args);
        assert.match(auto('read'),/OpenCV/);
        assert(!denied(route) && !denied(visual) && !denied('',edit));
        assert(denied(route,{session_id:randomUUID()}));
        event('PostToolUse',visual,{tool_response:{exit_code:0}});
        assert.equal(event('Stop').decision,'block');
        auto('found','Duplicate detected');
        auto('record','frame-47',false);
        const notes=join(cwd,config.workAreas.automation.notes);
        appendFileSync(notes,'\nDuplicate detected in frame-47\n');
        auto('record','frame-47');
        assert(!event('Stop').decision);
        appendFileSync(notes,'New method\n');
        assert(denied(visual));
        auto('read');
        assert(!denied(visual));
        event('PostToolUse',visual,{tool_response:{exit_code:0}});
        auto('repeat','Known frame-47 rejection');
        assert(!event('Stop').decision);
        copyFileSync(join(root,config.workAreas.automation.notes),notes);
        assert(denied(probe,{agent_id:'another'}));
        assert(denied('bash ConanExiles/_config/pult.sh scan'));
        event('PostToolUse',probe,{tool_response:{exit_code:1}});
        assert.equal(event('Stop').decision,'block');
        cli('repeat',null,false);
        cli('repeat','Known rejection reproduced in 45c');
        assert(!event('Stop').decision);
        event('PostToolUse');
        cli('found','Fresh test observation');
        assert(denied(probe));
        cli('repeat','No new information',false);
        cli('record','evidence45',false);
        const file=join(cwd,config.workAreas.oblivion.notes);
        appendFileSync(file,'\nFresh test observation\n');
        cli('record','evidence45',false);
        appendFileSync(file,'evidence45\n');
        cli('record','evidence45');
        assert(!event('Stop').decision);
        appendFileSync(file,'Another change\n');
        assert(denied(probe));
        cli('read');
        assert(!denied(probe));
        event('SessionStart',probe,{source:'compact'});
        assert(denied(probe));
        assert(denied(visual));
        copyFileSync(join(root,config.workAreas.oblivion.notes),file);
        console.log(client,'read, session isolation, failed probe, evidence, recovery and reset passed');
    }
} finally {
    rmSync(cwd,{recursive:true,force:true});
}
