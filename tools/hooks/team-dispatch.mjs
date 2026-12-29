// [TESTED: 2026-12-29 · testcases/reports/2026-12-29_team_areas.md] Check launches and explicit
// RemoteLLM assignments. The board remains authoritative for concurrent claims.
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {areaOf, ownersOf, rowsOf} from '../team-board.mjs';

const root = new URL('../../', import.meta.url);
const board = new URL('TEAM_STATUS.md',root);

export function assignmentArea(message) {
    // Ordinary replies, evidence and coordination messages do not assign work.
    return areaOf(message) || areaOf(/--work\s+["']?(\[[a-z0-9_-]+\])/i.exec(message)?.[1]);
}

export function conflict(rows, area, recipient='') {
    if (!area) return '';
    const seats = ownersOf(rows).get(area) || [];
    if (!seats.length) return '';
    const matches = rows.filter(r => /^[a-f0-9]{8}$/i.test(r.id) &&
        recipient.startsWith(r.id) && !r.state.startsWith('⚫'));
    if (seats.length === 1 && matches.length === 1 && matches[0].seat === seats[0]) return '';
    return `KUMM · [${area}] уже у ${seats.join(', ')}. Выбери другое направление через /team-rebalance.`;
}

export function preflight(message) {
    const area = assignmentArea(message);
    if (!area) throw new Error('Include --work "[area] deliverable" in the helper brief. Use /team-assign.');
    const notice = conflict(rowsOf(readFileSync(board,'utf8')).rows, area);
    if (notice) throw new Error(notice);
}

// No network calls, message storage, or interpretation of normal conversation.
export function beforeSend(event) {
    if (event.hook_event_name !== 'PreToolUse' || event.agent_id ||
        !/^(?:mcp__)?remotellm__send_message$/i.test(event.tool_name || '')) return;
    const {chat,message} = event.tool_input || {};
    if (typeof chat !== 'string' || typeof message !== 'string') return;
    const area = assignmentArea(message);
    if (!area || JSON.parse(readFileSync(new URL('.kaif/kaif.json',root),'utf8').replace(/^\uFEFF/, '')).hooks === 'off') return;
    const note = conflict(rowsOf(readFileSync(board,'utf8')).rows, area, chat);
    if (note) return {hookSpecificOutput:{hookEventName:'PreToolUse',
        permissionDecision:'deny', permissionDecisionReason:note}};
}

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
    try {
        const answer = beforeSend(JSON.parse(readFileSync(0,'utf8').replace(/^\uFEFF/,'')));
        if (answer) process.stdout.write(JSON.stringify(answer));
    } catch {
        // A missing board must not swallow a message, particularly a stop.
    }
}
