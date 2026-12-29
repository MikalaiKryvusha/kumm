// End-to-end idle regression on both actual client routes. No live chat or token.
import assert from 'node:assert/strict';
import {randomUUID} from 'node:crypto';
import {existsSync, readFileSync, mkdirSync, mkdtempSync, writeFileSync, rmSync} from 'node:fs';
import {createServer} from 'node:http';
import {join, dirname} from 'node:path';
import {fileURLToPath, pathToFileURL} from 'node:url';
import {spawn} from 'node:child_process';
const root = fileURLToPath(new URL('../', import.meta.url));
const tmp = join(root, '.work', 'tmp');
mkdirSync(tmp,{recursive:true});
const work = mkdtempSync(join(tmp,'coord_hook_'));
const put = (path, body) => {
    const file = join(work,path);
    mkdirSync(dirname(file),{recursive:true});
    writeFileSync(file,body);
};
const leader = randomUUID(), session = randomUUID();
const helper = (id=randomUUID()) => ({id, sessionId:randomUUID(), projectId:'kumm',
    status:'idle', archived:false, context:{percentage:50}, lastPreview:'never-export-content'});
const peers = [helper(),helper(),helper()];
const chief = {...helper(leader),sessionId:session,status:'working'};
let chats=[chief,...peers], seen=0, down=false;
const server = createServer((req,res)=>{
    seen++;
    assert.equal(req.method,'GET');
    assert.equal(req.url,'/api/chats');
    assert.equal(req.headers.authorization,'Bearer dummy-credential');
    res.writeHead(down?503:200,{'content-type':'application/json'});
    res.end(JSON.stringify(chats));
});
await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
try {
    for(const path of ['tools/hooks/philosophy-moment.mjs','tools/hooks/coordinator-work.mjs',
            'tools/team-board.mjs','tools/hooks/team-dispatch.mjs','tools/open_chat.mjs','.claude/auto-relay/next-chat.mjs']){
        if(existsSync(join(root,path)))put(path,readFileSync(join(root,path)));
    }
    put('.kaif/kaif.json','{}');
    put('config.json',JSON.stringify({port:server.address().port,token:'dummy-credential'}));
    for(const c of peers)put('.kaif/codex-runtime/helpers/'+c.id,'helper\n');
    const header=readFileSync(join(root,'tools/team-board.mjs'),'utf8').match(/const HEAD = '([^']+)'/)[1];
    const row=(name,c,state='🔴 работает')=>'| '+[name,name,'code','main',state,'work','—','today',c.id.slice(0,8)].join(' | ')+' |';
    function board(){
        put('TEAM_STATUS.md',[header,'|---|',row('coord37',chief),row('lake36',peers[0]),
            row('quest36',peers[1],'🟢 свободен'),row('pack36',peers[2],'🟡 ждёт')].join('\n'));
    }
    board();
    // Exercise the real CLI and its exclusive board lock. A refused assignment
    // must not take another seat's work or leave an incomplete row behind.
    const cli = (args, who, input='') => new Promise((resolve,reject) => {
        const p=spawn(process.execPath,args,{cwd:work,windowsHide:true,env:{...process.env,
            KUMM_TEAM_SESSION:who.id, CLAUDE_CODE_SESSION_ID:'', CODEX_THREAD_ID:who.sessionId,
            REMOTELLM_CONFIG:join(work,'config.json')}});
        let out='';
        p.stdout.on('data',v=>out+=v);
        p.stderr.on('data',v=>out+=v);
        p.on('error',reject);
        p.on('close',code=>resolve({code,out}));
        p.stdin.end(input);
    });
    const task = (who,...args) => cli(['tools/team-board.mjs',...args],who);
    const claim = (who,key) => task(who,'set','--busy','--work','['+key+'] '+who.id.slice(0,4));
    const copy = () => readFileSync(join(work,'TEAM_STATUS.md'),'utf8');
    assert.equal((await claim(chief,'anvil')).code,0);
    const clash=await Promise.all([claim(peers[0],'item_quality'),claim(peers[1],'ITEM-QUALITY')]);
    assert.deepEqual(clash.map(x=>x.code).sort(),[0,1]);
    const a=clash.findIndex(x=>x.code===0), b=1-a;
    const owner=peers[a], other=peers[b];
    assert.equal((await task(owner,'set','--blocked','--waiting','coord37: interface')).code,0);
    const prior=copy();
    assert.equal((await claim(other,'item_quality')).code,1);
    const newSeat=helper();
    assert.match((await task(newSeat,'join','spare','--work','[anvil] different description')).out,/coord37/);
    assert.match((await task(newSeat,'join','spare','--work','no area')).out,/team-assign/);
    assert.match((await task(newSeat,'join','spare','--work','[alone]')).out,/team-assign/);
    assert.equal(copy(),prior);
    assert.equal((await task(newSeat,'join','spare','--work','[tools] CLI')).code,0);
    assert.equal((await task(newSeat,'leave')).code,0);
    assert.equal((await task(chief,'directions','tools')).code,0);
    assert.equal((await task(chief,'directions','item_quality')).code,1);
    assert.equal((await task(owner,'set','--free','--asking','another area')).code,0);
    assert.equal((await claim(other,'item_quality')).code,0);
    assert.equal((await claim(owner,'npc_generation')).code,0);
    assert.equal((await task(chief,'directions')).code,0);
    put('job.txt','resume\n--work "[anvil] another build"');
    const open = ['tools/open_chat.mjs','job.txt','assignment','helper','--look'];
    assert.match((await cli(open,chief)).out,/team-rebalance/);
    assert.equal(seen,0,'duplicate opening reached RemoteLLM');
    put('job.txt','resume\n--work "[new_area] independent"');
    assert.equal((await cli(open,chief)).code,0);
    console.log('Concurrent ownership, refusal, blocked handoff, retry and launch preflight passed');
    // Both attempts start before either developer has a board row. Only one
    // reaches the provider. No live chat is ever created by this fixture.
    const {launchArea}=await import(pathToFileURL(join(work,'tools/team-board.mjs')));
    const arriving=helper();
    let calls=0;
    const start=async()=>{calls++;return {ok:true,created:true,chatId:arriving.id};};
    const results=await Promise.allSettled([launchArea('docks',start),launchArea('docks',start)]);
    assert.equal(calls,1);
    assert.equal(results.filter(r=>r.status==='rejected').length,1);
    assert.equal((await task(chief,'directions','docks')).code,1);
    const alias={...arriving,id:arriving.id.slice(0,8)+randomUUID().slice(8)};
    assert.equal((await task(alias,'join','pier','--work','[docks] Build support')).code,1);
    assert.equal((await task(arriving,'join','pier','--work','[other] drift')).code,1);
    assert.equal((await task(arriving,'join','pier','--work','[docks] Build support')).code,0);
    assert.doesNotMatch(copy(),/launch_docks/);
    assert.equal((await task(chief,'cancel-launch','docks',arriving.id.slice(0,8))).code,1);
    await launchArea('river',async()=>({ok:false,created:false}));
    assert.equal((await task(chief,'directions','river')).code,0);
    const uncertain=helper();
    await launchArea('river',async()=>({ok:false,created:true,chatId:uncertain.id}));
    assert.equal((await task(chief,'directions','river')).code,1);
    assert.equal((await task(arriving,'cancel-launch','river',uncertain.id.slice(0,8))).code,1);
    assert.equal((await task(chief,'cancel-launch','river','wrong')).code,1);
    assert.equal((await task(chief,'cancel-launch','river',uncertain.id.slice(0,8))).code,0);
    assert.equal((await task(chief,'directions','river')).code,0);
    console.log('One send before join, verified ownership, failed launch, uncertain delivery and release passed');
    for(const file of ['.codex/hooks.json','.claude/settings.json']){
        board();
        const config=JSON.parse(readFileSync(join(root,file),'utf8'));
        const pre=config.hooks.PreToolUse.find(h=>h.hooks.some(x=>JSON.stringify(x).includes('team-dispatch.mjs')));
        const tool='mcp__remotellm__send_message';
        assert.ok(new RegExp(pre.matcher).test(tool));
        const route=pre.hooks.find(x=>JSON.stringify(x).includes('team-dispatch.mjs'));
        const preArgs=route.args?.map(v=>v.replace('${CLAUDE_PROJECT_DIR}',work)) ??
            route.command.split(' ').slice(1);
        const prepare=async (chat,message)=>{
            const r=await cli(preArgs,chief,JSON.stringify({hook_event_name:'PreToolUse',tool_name:tool,
                tool_input:{chat,message}}));
            assert.equal(r.code,0,r.out);
            return r.out && JSON.parse(r.out).hookSpecificOutput.permissionDecision;
        };
        assert.equal((await claim(peers[0],'anvil')).code,0);
        assert.equal(await prepare(peers[1].id,'[anvil] another task'),'deny');
        assert.equal(await prepare(peers[0].id,'[anvil] continue'),'');
        assert.equal(await prepare(peers[1].id,'[quality] other task'),'');
        assert.equal(await prepare(peers[1].id,'Stop work on Anvil'),'');
        board();
        const run=async (event='PostToolUse',who=chief,extra={})=>{
            const route=config.hooks[event].flatMap(h=>h.hooks).find(h=>JSON.stringify(h).includes('philosophy-moment.mjs'));
            const args=route.args?.map(a=>a.replace('${CLAUDE_PROJECT_DIR}',work)) ??
                ['-e',route.command.match(/^node -e "(.+)"$/)[1]];
            const env={...process.env,REMOTELLM_CHAT_ID:who.id,REMOTELLM_CONFIG:join(work,'config.json'),
                CODEX_THREAD_ID:who.sessionId};
            const p=spawn(process.execPath,args,{cwd:work,env,windowsHide:true});
            let out='',err='';
            p.stdout.on('data',v=>out+=v);
            p.stderr.on('data',v=>err+=v);
            p.stdin.end(JSON.stringify({hook_event_name:event,session_id:who.sessionId,cwd:work,
                tool_name:'exec_command',tool_input:{cmd:'git status'},prompt:'[RemoteLLM] result',...extra}));
            await new Promise((resolve,reject)=>p.on('close',code=>code===0?resolve():reject(new Error(err))));
            assert.doesNotMatch(out+err,/dummy-credential|never-export-content|127\.0\.0\.1/);
            return out ? JSON.parse(out).hookSpecificOutput.additionalContext : '';
        };
        chief.sessionId=randomUUID();
        for(const c of peers){c.status='idle';c.context.percentage=50;c.archived=false;c.projectId='kumm';}
        const before=seen;
        const msg=await run();
        for(const n of ['lake36','quest36','pack36','send_message'])assert.ok(msg.includes(n),file+' missed '+n);
        assert.equal(seen,before+1);
        await run();
        await run('PostToolUse',peers[0]);
        await run('PostToolUse',chief,{agent_id:'inner'});
        await run('UserPromptSubmit',chief,{session_id:randomUUID()});
        assert.equal(seen,before+1);
        const closed = readFileSync(join(work,'TEAM_STATUS.md'),'utf8').replace('🟢 свободен','⚫ закрыт');
        put('TEAM_STATUS.md',closed);
        assert.doesNotMatch(await run('UserPromptSubmit'), /quest36/);
        board();
        chats.push(helper(peers[0].id.slice(0,8)+randomUUID().slice(8)));
        assert.match(await run('UserPromptSubmit'), /неоднозначные/);
        chats.pop();
        peers[0].status='working';peers[1].archived=true;peers[2].projectId='elsewhere';
        assert.doesNotMatch(await run('UserPromptSubmit'),/send_message/);
        assert.match(await run('UserPromptSubmit'),/team-assign/);
        // A legacy or manually merged board may already contain an overlap.
        put('TEAM_STATUS.md',copy().replaceAll(' | code |',' | [anvil] code |'));
        assert.match(await run('UserPromptSubmit'),/дублируется.*coord37.*lake36/);
        assert.equal((await claim(peers[0],'item_quality')).code,0);
        assert.doesNotMatch(await run('UserPromptSubmit'),/дублируется|team-assign/);
        board();
        peers[0].status='idle';peers[0].context.percentage=81;
        assert.match(await run('UserPromptSubmit'),/передач/i);
        const closedFile = '.kaif/codex-runtime/'+peers[0].sessionId+'/closed';
        put(closedFile,'closed');
        assert.doesNotMatch(await run('UserPromptSubmit'),/lake36/);
        peers[0].sessionId=randomUUID();
        down=true;
        assert.match(await run('UserPromptSubmit'),/list_chats/);
        down=false;
        peers[0].context.percentage=51;
        assert.match(await run('UserPromptSubmit'),/lake36/);
        console.log(file,'idle, cooldown, isolation, handover, failure and retry passed');
    }
} finally {
    server.close();
    if(dirname(work)===tmp && work.startsWith(join(tmp,'coord_hook_'))) rmSync(work,{recursive:true,force:true});
}
