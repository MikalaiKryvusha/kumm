// End-to-end idle regression on both actual client routes. No live chat or token.
import assert from 'node:assert/strict';
import {randomUUID} from 'node:crypto';
import {existsSync, readFileSync, mkdirSync, mkdtempSync, writeFileSync, rmSync} from 'node:fs';
import {createServer} from 'node:http';
import {join, dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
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
            'tools/team-board.mjs','.claude/auto-relay/next-chat.mjs']){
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
    for(const file of ['.codex/hooks.json','.claude/settings.json']){
        const config=JSON.parse(readFileSync(join(root,file),'utf8'));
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
