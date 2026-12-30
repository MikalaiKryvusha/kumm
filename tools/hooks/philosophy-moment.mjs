// A reminder for the main agent. Judgment and the public message belong to the agent.
// One local dispatcher for both clients. Inspect operation names only, never
// the transcript or game data. The separate KAIF work-area hook owns the evidence check.
import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('../../', import.meta.url));
// Local, advisory only. The agent verifies materiality and reads the actual
// issue history. Never infer a repository from a local bug number or echo input.
function issueProgress(event) {
    const result = event.tool_response;
    if (result?.isError || result?.is_error || result?.success === false ||
        Number(result?.exit_code ?? result?.exitCode ?? 0) !== 0) return '';
    const input = event.tool_input ?? {};
    const command = String(input.command ?? input.cmd ?? input.code ?? '');
    const edit = /(?:apply_patch|write|edit|multiedit)$/i.test(event.tool_name ?? '');
    const text = event.hook_event_name === 'UserPromptSubmit' ? event.prompt :
        edit ? (typeof input === 'string' ? input : JSON.stringify(input)) : '';
    const linked = /github\.com\/[^/\s]+\/[^/\s]+\/issues\b|\bissues?\b|ишью|(?:^|[\s(])#\d+\b/i.test(text);
    const record = /(?:^|[/"'\s])(?:bugs\/|testcases\/reports\/|STATUS\.md\b)/i;
    const checkpoint = /\bgit(?:\.exe)?\s+(?:(?:-C|--git-dir)\s+(?:"[^"]+"|'[^']+'|\S+)\s+)*(?:commit|push)\b|--begin-handoff\b/i.test(command);
    const write = /\b(?:Set-Content|Add-Content|Out-File|WriteAllText|AppendAllText)\b/i.test(command);
    if (!linked && !checkpoint && !(edit && record.test(text.replaceAll('\\','/'))) &&
        !(write && record.test(command.replaceAll('\\','/')))) return '';
    return 'KUMM · GitHub issue progress (HOUSE_RULES.md). Match this work to the correct repository and issue. ' +
        'Read the full issue and all comments first. If there is material new verified progress or a blocker, ' +
        'post a concise update with scope, release status and remaining work. Avoid duplicates. Read back the comment. ' +
        'If the read fails, retry before posting. In a team only the coordinator posts, helpers report to them. ' +
        'No private details, promises, player replies or issue closure.';
}
function engineNote(event) {
    if (event.hook_event_name !== 'PostToolUse') return '';
    const result = event.tool_response;
    if (result?.isError || result?.is_error || Number(result?.exit_code ?? 0) !== 0) return '';
    const input = event.tool_input;
    const command = String(input?.command ?? input?.cmd ?? input?.code ?? '').replaceAll('\\', '/');
    const probe = /\.work\/[^\s'"]+\/(?:probe|observe|layer|view|audit|waterread)\.py\b/i.test(command);
    const oblivion = /komp-(?:scene\/scene|editor\/call)\.py\s+|\b(?:ReflectionTraceScreenTexturesCS|KompScene|OblivionRemastered)\b/i.test(command);
    const other = /(?:tools\/h\.sh\s+["']?(?:dump|fieldon|callon|find|mats|comps)|\bilspycmd\b|\bdxc(?:\.exe)?\s+-dumpbin\b)/i.test(command);
    if (!oblivion && !other && !probe) return '';
    if (!other && !/\b(?:python(?:3|\.exe)?|lua|rg|Get-Content|retoc(?:\.exe)?|dxc(?:\.exe)?)\b/i.test(command)) return '';
    const target = oblivion ? '../OblivionRemastered/researches/132_instances.md and games/OblivionRemastered/GAME_ARCHITECTURE_INTERNAL_MAP.md' : 'the game notebook and GAME_ARCHITECTURE_INTERNAL_MAP.md';
    return 'KUMM · Engine observation. New or corrected fact? Record it now in ' + target +
        ' (one source and a link), with the version, evidence and limits. Skip duplicates. Keep hypotheses separate. ' +
        'Use /game-knowledge for the route. Check node .kaif/hooks/work-area-knowledge.mjs pending --current. ' +
        'Declare new facts with found before editing, record the evidence, or give the existing source with repeat.';
}
function automationNote(event) {
    if (event.hook_event_name !== 'UserPromptSubmit' || /^\[RemoteLLM\]/.test(event.prompt)) return '';
    if (!/game-automation|opencv|selenium|simplemmo|пут[ьи][ -]скрипт|(?:автоматизац|автотест|автоматик|тестов\S* (?:инструмент|фреймворк))|(?:провер|тестир|прогон|пульт)[^.\n]{0,60}(?:в игре|игр[ыуе]|стенд)|(?:game|komp) (?:test|automation|remote)|^resume\s+[\s\S]{0,60}координатор/i.test(event.prompt)) return '';
    return 'KUMM · Use /game-automation and /game-knowledge. Read node .kaif/hooks/work-area-knowledge.mjs read automation. ' +
        'Reuse the last tested route. Advance on engine and widget replies. For visual searches use small OpenCV regions. ' +
        'Measure the largest gap, test the improvement and record the evidence before handover.';
}
const interval = 10 * 60 * 1000;
const instruction = 'KAIF · PHILOSOPHY.md. When a finding calls for a principle, say so in ordinary chat immediately, before the next dependent action. State the observation, name the principle, explain the connection and the adjustment. Apply it, verify the result and report it. Skip principle commentary for routine results. Do not wait for this reminder.';

async function remind(event) {
    const name = event?.hook_event_name;
    if (name !== 'UserPromptSubmit' && name !== 'PostToolUse') return;
    // A main session started with --agent can also have agent_type.
    if (event.agent_id || typeof event.session_id !== 'string' || !event.session_id.trim()) return;
    if (name === 'UserPromptSubmit') {
        if (typeof event.prompt !== 'string' || !event.prompt.trim() ||
            /^\s*<(?:task-notification|system-reminder|agent-message)\b/.test(event.prompt)) return;
    } else if (typeof event.tool_name !== 'string' || !event.tool_name.trim()) return;
    const config = JSON.parse(readFileSync(join(root, '.kaif', 'kaif.json'), 'utf8').replace(/^\uFEFF/, ''));
    if (config.hooks === 'off') return;

    // Sample the helper roster independently of the ten-minute philosophy reminder.
    const {checkCoordinator} = await import('./coordinator-work.mjs');
    const line = [automationNote(event), engineNote(event), issueProgress(event), await checkCoordinator(root,event)].filter(Boolean).join('\n');
    const emit = text => {
        if (text) process.stdout.write(JSON.stringify({
            hookSpecificOutput: { hookEventName: name, additionalContext: text }
        }));
    };
    // Empty exclusive stamps coalesce concurrent commands. Check the preceding
    // interval too, so crossing a clock boundary cannot repeat a recent reminder.
    const key = createHash('sha256').update(event.session_id).digest('hex');
    const now = Date.now();
    const slot = Math.floor(now / interval);
    const dir = join(root, '.work', 'philosophy-moment');
    const file = n => join(dir, key + '-' + n);
    if (statSync(file(slot), { throwIfNoEntry: false })) return emit(line);
    const last = statSync(file(slot - 1), { throwIfNoEntry: false });
    if (last && now - last.mtimeMs < interval) return emit(line);
    mkdirSync(dir, { recursive: true });
    writeFileSync(file(slot), '', { flag: 'wx' });
    emit([instruction,line].filter(Boolean).join('\n'));
}

try {
    await remind(JSON.parse(readFileSync(0, 'utf8').replace(/^\uFEFF/, '')));
} catch {
    // Concurrent winner, malformed input or unavailable storage. Never block work.
}
