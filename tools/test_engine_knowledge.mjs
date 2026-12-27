// Exercise the actual registered hooks, including the Codex project launcher.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {spawnSync} from 'node:child_process';
import {randomUUID} from 'node:crypto';
import {fileURLToPath} from 'node:url';
const root=fileURLToPath(new URL('../',import.meta.url));
for (const file of ['.codex/hooks.json','.claude/settings.json']) {
  const config=JSON.parse(readFileSync(new URL('../'+file,import.meta.url),'utf8'));
  const hooks=config.hooks.PostToolUse.flatMap(group=>group.hooks);
  const route=hooks.find(h=>JSON.stringify(h).includes('philosophy-moment.mjs'));
  const args=route.args?.map(a=>a.replace('${CLAUDE_PROJECT_DIR}',root)) ??
    ['-e',route.command.match(/^node -e "(.+)"$/)[1]];
  const session_id=randomUUID();
  function invoke(tool_name,tool_input,tool_response={},hook_event_name='PostToolUse') {
    const input=JSON.stringify({hook_event_name,session_id,cwd:root,tool_name,tool_input,tool_response});
    const result=spawnSync(process.execPath,args,{cwd:root,input,encoding:'utf8',windowsHide:true});
    assert.equal(result.status,0,result.stderr);
    if (!result.stdout) return '';
    const response=JSON.parse(result.stdout);
    assert(!response.decision);
    return response.hookSpecificOutput.additionalContext;
  }
  const cmd='python -B -I -X utf8 testcases/tools/komp-editor/call.py waterread';
  const first=invoke('shell_command',{command:cmd});
  assert.match(first,/PHILOSOPHY/);
  assert.match(first,/132_instances/);
  assert.match(invoke('exec_command',{cmd}),/GAME_ARCHITECTURE_INTERNAL_MAP/);
  assert.match(invoke('Bash',{command:'dxc -dumpbin ReflectionTraceScreenTexturesCS.dxil'}),/132_instances/);
  assert.match(invoke('PowerShell',{command:'python .work/island143/probe.py geometry'}),/game notebook/);
  assert.match(invoke('PowerShell',{command:'python .work/other/probe.py actor'}),/game notebook/);
  assert.match(invoke('Bash',{command:'bash SvarogsDream/tools/h.sh "dump foo"'}),/GAME_ARCHITECTURE_INTERNAL_MAP/);
  assert.equal(invoke('Bash',{command:'git status'}),'');
  assert.equal(invoke('shell_command',{command:cmd},{exit_code:1}),'');
  assert.equal(invoke('Bash',{command:cmd},{},'Stop'),'');
  console.log(file,'passed');
}
