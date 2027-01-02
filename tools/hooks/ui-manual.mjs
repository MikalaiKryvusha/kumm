import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, rmSync, statSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { refusal } from './russian-texts.mjs';

const root = fileURLToPath(new URL('../../', import.meta.url));
const guide = join(root, 'manuals', 'README.md');
const hour = 60 * 60 * 1000;
const uiPath = /(?:^|[\s"'=/\\])(?:design|ui|gui|hud|widgets?|mockups?|components)[/\\]|\.(?:css|scss|xaml|uxml|uss|tscn|html|tsx|jsx|vue|svelte)\b|(?:LauncherWindow|ConanWidgets|native-preview)\.(?:cs|js)\b/i;
const kuips = /(?:^|[/\\\s"'])kuips(?:\.mjs)?\s+(?:shoot|build|layout|check|library)\b/i;
const uiPrompt = /\b(?:UI|UX|GUI|KUIPS|HUD|WebView2|mockups?|widget)\b|(?:интерфейс|макет|куипс|виджет|вёрстк|верстк|плашк|шестер[её]нк|стиль лаунчера|дизайн экран)/iu;

function isUiWork(event) {
    if (event.hook_event_name === 'UserPromptSubmit') return uiPrompt.test(event.prompt || '');
    if (event.hook_event_name !== 'PreToolUse') return false;
    const tool = event.tool_name || '';
    const input = event.tool_input || {};
    if (/kuips/i.test(tool)) return true;
    const file = input.file_path || input.path;
    if (file && uiPath.test(file)) return true;
    const command = typeof input === 'string' ? input : input.command || input.cmd || input.patch || input.input || '';
    if (typeof command !== 'string' || /^\s*git\s+(?:add|commit|diff|status|log)\b[^\r\n;]*$/i.test(command)) return false;
    return kuips.test(command) || uiPath.test(command) || uiPath.test(input.workdir || '');
}

function run(event) {
    const session = event.session_id || process.env.CODEX_THREAD_ID;
    if (!session) return;
    // The Russian texts of the product ask for their manual first, the same place because both engines run this file before every tool.
    const closed = refusal(event);
    if (closed) { process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: 'PreToolUse', permissionDecision: 'deny', permissionDecisionReason: closed } })); return; }
    const key = createHash('sha256').update(JSON.stringify([session, event.agent_id || ''])).digest('hex');
    const dir = join(root, '.work', 'ui-manual-hook');
    const stamp = join(dir, key);
    if (event.hook_event_name === 'PreCompact' || (event.hook_event_name === 'SessionStart' && event.source === 'compact')) {
        rmSync(stamp, { force: true });
        return;
    }
    if (!isUiWork(event)) return;
    const last = statSync(stamp, { throwIfNoEntry: false });
    if (last && Date.now() - last.mtimeMs < hour) return;
    const manual = readFileSync(guide, 'utf8').trim();
    mkdirSync(dir, { recursive: true });
    writeFileSync(stamp, '', { flag: last ? 'w' : 'wx' });
    const additionalContext = `Перед работой с UI прочитай manuals/gui_ui_ux/SUMMARY.md. Для нового экрана сверь также ui_components и design_schemes. Путь к указателю KUMM: ${guide}.\n${manual}`;
    process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: event.hook_event_name, additionalContext } }));
}

try { run(JSON.parse(readFileSync(0, 'utf8').replace(/^\uFEFF/, ''))); }
catch (error) {
    if (error.code !== 'EEXIST') process.stderr.write(`KUMM UI manual: ${error.message}\n`);
}
