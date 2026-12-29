// [TESTED: 2026-12-29 · testcases/reports/2026-12-29_coordinator_work.md]
// Rule 5. Read current RemoteLLM status only. Never dispatch or wake a peer.
// The shared dispatcher calls this on both clients. Never persist chat contents or credentials.
import {existsSync, mkdirSync, readFileSync, statSync, writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {areaOf, ownersOf, rowsOf} from '../team-board.mjs';
import {remoteSettings} from '../../.claude/auto-relay/next-chat.mjs';

const uuid = /^[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}$/i;
const coordinator = /^coord(?:inator)?\d*$/;
const interval = 20_000;
const failure = 'KUMM · Координатор, статус помощников неизвестен. Проверь list_chats и доску сейчас. Проверь следующую задачу по программированию у каждого.';

// Use the live chat id or its session id. A prefix collision never selects a recipient.
function matches(row, chat) {
    return /^[a-f0-9]{8}$/i.test(row.id) &&
        (chat.id?.startsWith(row.id) || chat.sessionId?.startsWith(row.id));
}

export function inspect(rows, chats, own, session, registered) {
    const me = chats.find(c => c.id === own && c.sessionId === session && !c.archived);
    if (!me || me.projectId !== 'kumm') return '';
    const team = chats.filter(c => c.projectId === me.projectId && !c.archived && uuid.test(c.id));
    const leaders = rows.filter(r => coordinator.test(r.seat) && !r.state.startsWith('⚫') && matches(r,me));
    if (leaders.length !== 1) return '';
    const idle = [], finishing = [], ambiguous = [], pending = [], active = [...leaders];
    for (const r of rows) {
        if (coordinator.test(r.seat) || r.state.startsWith('⚫')) continue;
        if (r.seat.startsWith('launch_') && r.branch === 'pending') {
            if (r.doing === 'Check delivery before retry' ||
                team.some(c => c.id === r.session && c.status === 'idle')) pending.push(r.seat);
            continue;
        }
        const hits = team.filter(c => c.id !== me.id && matches(r,c));
        if (hits.length > 1) { ambiguous.push(r.seat); continue; }
        const c = hits[0];
        if (!c || !registered(c.id,c.sessionId)) continue;
        const pct = c.context?.percentage;
        if (Number.isFinite(pct) && pct >= 80) {
            if (c.status === 'idle') finishing.push(r.seat);
            continue;
        }
        if (c.status === 'idle') idle.push(r.seat);
        else if (c.status === 'working') active.push(r);
    }
    const notes = [];
    if (pending.length) notes.push('Сверь доставку в list_chats для ' + pending.join(', ') +
        '. До подтверждения не запускай второй чат. Следуй /team-rebalance.');
    if (active.length > 1) {
        const missing = active.filter(r => !areaOf(r.work) || r.state.startsWith('🟢'));
        if (missing.length) notes.push('Не указано отдельное направление у ' +
            missing.map(r => r.seat).join(', ') + '. Назначь самостоятельный результат через /team-assign.');
        for (const [area, seats] of ownersOf(active)) {
            if (seats.length > 1) notes.push(`Работа дублируется [${area}] у ${seats.join(', ')}. ` +
                'Оставь одного исполнителя. Перераспредели остальных через /team-rebalance и сверь доску.');
        }
    }
    if (idle.length) notes.push('Без работы: ' + idle.join(', ') +
        '. Сейчас проверь list_chats и окно каждого. При открытой очереди сразу выдай через send_message конкретную задачу по программированию и следующую за ней, файлы и критерий проверки. Проверь доставку. Если препятствие осталось, дай независимую работу. Не жди завершения своего шага.');
    if (finishing.length) notes.push('Проверь передачу работы у ' + finishing.join(', ') +
        '. Окно достигло порога завершения. Не давай новый блок закрывающемуся чату.');
    if (ambiguous.length) notes.push('Сверь неоднозначные места через list_chats: ' + ambiguous.join(', '));
    return notes.length ? 'KUMM · Координатор. ' + notes.join(' ') +
        ' Не буди закрытых и остановленных владельцем.' : '';
}

export async function checkCoordinator(root, event) {
    const own = process.env.REMOTELLM_CHAT_ID;
    const session = event.session_id;
    if (!uuid.test(own) || !uuid.test(session) || event.agent_id ||
        (process.env.CODEX_THREAD_ID && process.env.CODEX_THREAD_ID !== session)) return '';
    const board = join(root, 'TEAM_STATUS.md');
    if (!existsSync(board)) return '';
    let rows;
    try {
        rows = rowsOf(readFileSync(board,'utf8')).rows;
    } catch { return ''; }
    if (!rows.some(r => coordinator.test(r.seat) && !r.state.startsWith('⚫') &&
            matches(r,{id:own, sessionId:session}))) return '';
    try {
        const dir = join(root,'.work','coordinator-work');
        const stamp = join(dir,session);
        const prompt = event.hook_event_name === 'UserPromptSubmit';
        if (!prompt && Date.now() - (statSync(stamp,{throwIfNoEntry:false})?.mtimeMs ?? 0) < interval) return '';
        mkdirSync(dir,{recursive:true});
        // Reserve this check before the GET, including on timeout.
        writeFileSync(stamp,'');
        const cfg = JSON.parse(readFileSync(remoteSettings(),'utf8').replace(/^\uFEFF/,''));
        const port = Number(cfg.port || 8787);
        if (!Number.isInteger(port) || port < 1 || port > 65535 || !cfg.token) return failure;
        const result = await fetch('http://127.0.0.1:'+port+'/api/chats',{
            method:'GET', redirect:'error', signal:AbortSignal.timeout(900),
            headers:{authorization:'Bearer '+cfg.token}
        });
        if (!result.ok) return failure;
        const chats = await result.json();
        if (!Array.isArray(chats) || !chats.some(c=>c.id===own && c.sessionId===session)) return failure;
        const runtime = join(root,'.kaif','codex-runtime');
        return inspect(rows,chats,own,session,(id,sid) =>
            existsSync(join(runtime,'helpers',id)) &&
            !(uuid.test(sid) && ['closed','handoff'].some(mark=>existsSync(join(runtime,sid,mark)))));
    } catch { return failure; }
}
