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
const skill = 'game-knowledge/SKILL.md';
for (const d of ['.agents', '.claude', '.cline', '.grok']) {
    assert.equal(read(d + '/skills/' + skill), read('.kaif/skills-canonical/' + skill));
}
mkdirSync(join(root, '.work/tmp'), {recursive:true});
const cwd = mkdtempSync(join(root, '.work/tmp/game_notes_'));
try {
    mkdirSync(join(cwd, '.kaif/hooks'), {recursive:true});
    for (const f of [script, marker, ...Object.values(config.workAreas).map(v=>v.notes)]) {
        const path = join(cwd, f);
        mkdirSync(join(path, '..'), {recursive:true});
        copyFileSync(join(root, f), path);
    }
    for (const client of ['.codex/hooks.json', '.claude/settings.json']) {
        const session = randomUUID();
        const hooks = JSON.parse(read(client)).hooks;
        const launch = phase => {
            const routes = hooks[phase].flatMap(group=>group.hooks).filter(h=>JSON.stringify(h).includes(script));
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
        const cli=(action,words,ok)=>run([script,action,'oblivion',...(words?[words]:[])],undefined,ok);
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
        copyFileSync(join(root,config.workAreas.oblivion.notes),file);
        console.log(client,'read, session isolation, failed probe, evidence, recovery and reset passed');
    }
} finally {
    rmSync(cwd,{recursive:true,force:true});
}
