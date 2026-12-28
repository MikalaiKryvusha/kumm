// Run real KUMM launch and closure entry points inside throwaway projects. No external calls.
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { randomUUID } from 'node:crypto';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { openNext } from '../../.claude/auto-relay/next-chat.mjs';

const root = mkdtempSync(resolve('.work/tmp/kaif-helper-'));
const kaif = join(root, '.kaif'), remote = join(root, 'remote.json');
const names = ['STATUS.md', 'FAREWELL_MESSAGE_FROM_THE_PREVIOUS_CHAT.md'];
const parent = randomUUID();
const contents = dir => names.map(name => readFileSync(join(dir, name), 'utf8'));
const hook = resolve('.kaif/hooks/codex-context.mjs');
const farewell = resolve('.kaif/hooks/stop-farewell-capture.mjs');
mkdirSync(kaif);
writeFileSync(join(kaif, 'kaif.json'), '{}');
writeFileSync(remote, JSON.stringify({ port: 8765, token: 'fixture' }));
process.env.REMOTELLM_CONFIG = remote;
for (const name of names) writeFileSync(join(root, name), 'coordinator');
const original = contents(root);

async function fixture(role, used = 96) {
  const chat = randomUUID(), id = randomUUID(), box = join(root, '.work','handovers',chat);
  let delivered;
  const before = global.fetch;
  global.fetch = async (url, opts) => {
    const path = new URL(url).pathname;
    const body = opts.body && JSON.parse(opts.body);
    let response = {};
    if (path === '/api/chats' && opts.method === 'GET') response = [{sessionId:parent,projectId:'kumm',engine:'codex'},
      {id:chat,projectId:'kumm',engine:'codex',modelChoice:'gpt-6.3-astra',model:'gpt-6.3-astra',effort:'xhigh',fullAuto:true,fullAccess:true}];
    else if (path === '/api/chats') response = {id:chat};
    else if (path.endsWith('/full-access')) response = {id:chat,fullAuto:true,fullAccess:true};
    else if (path.endsWith('/messages')) delivered = body.text;
    return Response.json(response);
  };
  try {
    const launch = await openNext({from:parent,role,cwd:root,prompt:'resume\nTest',title:'Same title'});
    assert.equal(launch.ok,true,launch.text);
  } finally { global.fetch = before; }
  const transcript = join(root,'rollout-'+id+'.jsonl');
  writeFileSync(transcript, [
    {type:'session_meta',payload:{id,cwd:root}},
    {type:'event_msg',payload:{type:'token_count',info:{model_context_window:100,last_token_usage:{total_tokens:used}}}}
  ].map(x=>JSON.stringify(x)).join('\n')+'\n');
  function run(args=[],event={},file=hook,remoteId=chat) {
    const ev={session_id:id,cwd:root,transcript_path:transcript,turn_id:'t',...event};
    const r=spawnSync(process.execPath,[file,...args],{cwd:root,encoding:'utf8',input:JSON.stringify(ev),
      env:{...process.env,CODEX_THREAD_ID:id,REMOTELLM_CHAT_ID:remoteId}});
    assert.ifError(r.error);
    return r;
  }
  const stop=()=>JSON.parse(run([],{hook_event_name:'Stop'}).stdout||'{}');
  const begin=()=>assert.equal(run(['--begin-handoff']).status,0);
  const finish=()=>run(['--handoff']);
  const denied=path=>JSON.parse(run([],{hook_event_name:'PreToolUse',tool_name:'Write',tool_input:{file_path:path}}).stdout||'{}').hookSpecificOutput?.permissionDecision==='deny';
  const capture=(remoteId)=>run([],{hook_event_name:'Stop',last_assistant_message:'Accidental root overwrite\n<!-- farewell -->'},farewell,remoteId);
  return {box,run,stop,begin,finish,denied,capture,delivered,id,chat};
}

try {
  const h=await fixture('helper');
  assert.equal(h.stop().decision,'block');
  h.begin();
  mkdirSync(h.box,{recursive:true});
  for(const name of names) writeFileSync(join(h.box,name),'helper '+name);
  const result=h.finish();
  assert.equal(result.status,0,result.stderr);
  assert.ok(h.delivered.includes(h.chat));
  assert.equal(h.capture('').status,0);
  assert.deepEqual(contents(root),original);
  assert.equal(h.stop().continue,false);
  assert.equal(h.stop().decision,undefined);
  assert.ok(existsSync(join(kaif,'codex-runtime',h.id,'closed')));
  assert.ok(!existsSync(join(kaif,'farewell-capture.json')));
  console.log('PASS helper closes independently, repeated Stop does not restart it');

  const other=await fixture('helper');
  assert.equal(other.stop().decision,'block');
  other.begin();
  assert.equal(other.denied(join(other.box,names[0])),false);
  assert.equal(other.denied(join(h.box,names[0])),true);
  assert.equal(other.denied(join(root,names[1])),true);
  mkdirSync(other.box,{recursive:true});
  writeFileSync(join(other.box,names[0]),'saved');
  assert.equal(other.finish().status,2);
  other.begin();
  writeFileSync(join(other.box,names[1]),'   ');
  assert.equal(other.finish().status,2);
  assert.equal(other.stop().decision,'block');
  writeFileSync(join(other.box,names[1]),'done');
  assert.equal(other.finish().status,0);
  assert.deepEqual(contents(root),original);
  console.log('PASS isolation, missing and blank files, retry and expedited tools');

  const interrupted=await fixture('helper',81);
  assert.equal(interrupted.run([],{hook_event_name:'Interrupt'}).status,0);
  for(const prompt of ['[RemoteLLM] Message from the agent of another chat', '[RemoteLLM] Reply to your message', '[RemoteLLM] There will be no reply']){
    interrupted.run([],{hook_event_name:'UserPromptSubmit',prompt});
    assert.match(interrupted.stop().stopReason,/owner/);
  }
  interrupted.run([],{hook_event_name:'UserPromptSubmit',prompt:'Continue'});
  assert.equal(interrupted.stop().decision,'block');
  interrupted.begin();
  for(const name of names)writeFileSync(join(root,name),'changed in another session');
  assert.equal(interrupted.finish().status,2);
  assert.equal(interrupted.capture().status,0);
  assert.deepEqual(contents(root),['changed in another session','changed in another session']);
  console.log('PASS owner stop survives delayed peer messages and root edits do not count for a helper');

  const stale=await fixture('helper',85);
  mkdirSync(stale.box,{recursive:true});
  for(const name of names)writeFileSync(join(stale.box,name),'earlier');
  stale.begin();
  assert.equal(stale.finish().status,2);
  const event={hook_event_name:'PreToolUse',tool_name:'apply_patch'};
  const force=await fixture('helper');
  force.stop();force.begin();
  const patch=path=>force.run([],{...event,tool_input:{command:'*** Begin Patch\n*** Update File: '+path+'\n*** End Patch'}});
  assert.equal(patch(join(force.box,names[1])).stdout,'');
  assert.match(patch(join(root,names[1])).stdout,/deny/);
  assert.equal(force.run([],{hook_event_name:'Stop'}).stdout.includes(force.chat),true);
  console.log('PASS stale files refused, scoped apply_patch, actionable Stop message');

  const main=await fixture('coordinator',81);
  assert.equal(main.stop().decision,'block');
  main.begin();
  assert.equal(main.finish().status,2);
  for(const name of names)writeFileSync(join(root,name),'new '+name);
  assert.equal(main.finish().status,0);
  main.capture();
  assert.match(contents(root)[1],/Accidental root overwrite/);
  assert.equal(main.stop().continue,false);
  console.log('PASS coordinator still requires and captures both root files');
} finally { rmSync(root,{recursive:true,force:true}); }
