// Check the actual project registrations with synthetic local events. Never invoke GitHub.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {spawnSync} from 'node:child_process';
import {randomUUID} from 'node:crypto';
import {fileURLToPath} from 'node:url';
const root=fileURLToPath(new URL('../',import.meta.url));
for(const file of ['.codex/hooks.json','.claude/settings.json']){
    const hooks=JSON.parse(readFileSync(root+file,'utf8')).hooks;
    const session_id=randomUUID();
    function run(tool_name,tool_input,extra={}){
        const name=tool_name?'PostToolUse':'UserPromptSubmit';
        const route=hooks[name].flatMap(g=>g.hooks).find(h=>JSON.stringify(h).includes('philosophy-moment.mjs'));
        const args=route.args?.map(a=>a.replace('$'+'{CLAUDE_PROJECT_DIR}',root)) ??
            ['-e',route.command.match(/^node -e "(.+)"$/)[1]];
        const input=JSON.stringify({session_id,hook_event_name:name,tool_name,tool_input,...extra});
        const r=spawnSync(process.execPath,args,{cwd:root,input,windowsHide:true,encoding:'utf8',timeout:5000});
        assert.equal(r.status,0,r.stderr);
        if(!r.stdout)return '';
        const data=JSON.parse(r.stdout);
        assert.equal(data.decision,undefined);
        assert.doesNotMatch(r.stdout,/never-echo/);
        return data.hookSpecificOutput.additionalContext;
    }
    const check=msg=>{
        assert.match(msg,/GitHub issue progress/);
        for(const term of [/all comments/i,/verified/i,/duplicate/i,/coordinator/i,/read back/i])
            assert.match(msg,term);
    };
    check(run('',{},{prompt:'Работаем по https://github.com/org/repo/issues/37 never-echo'}));
    check(run('',{},{prompt:'Проверь ишью №25'}));
    check(run('Edit',{file_path:'bugs/327_demo.md',new_string:'never-echo'}));
    check(run('apply_patch','*** Begin Patch\n*** Update File: testcases/reports/test.md\n+done\n*** End Patch'));
    check(run('Write',{file_path:'src/example.py',content:'Fixes #17'}));
    check(run('Bash',{command:'git -C another commit -F note.txt'}));
    check(run('exec_command',{cmd:'git push origin main'}));
    check(run('PowerShell',{command:'node .kaif/hooks/codex-context.mjs --begin-handoff'}));
    for(const text of [
        run('Bash',{command:'git status'}),
        run('Bash',{command:'git commit -F note'},{tool_response:{exit_code:1}}),
        run('Bash',{command:'git push'},{agent_id:'nested'}),
        run('Edit',{file_path:'bugs/demo.md'},{tool_response:{isError:true}}),
        run('Bash',{command:'gh issue comment 37 --body-file note.txt'}),
        run('Bash',{command:'Get-Content bugs/123.md'}),
        run('Write',{file_path:'voice/demo.txt',content:'never-echo'}),
        run('',{},{prompt:'never-echo'})])assert.doesNotMatch(text,/GitHub issue progress/);
    console.log(file,'issue history reminder and exclusions passed');
}
