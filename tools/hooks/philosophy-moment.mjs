// A reminder for the main agent. Judgment and the public message belong to the agent.
// No transcript access, content matching, decision, Stop handler or background timer.
import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('../../', import.meta.url));
const interval = 10 * 60 * 1000;
const instruction = 'KAIF · PHILOSOPHY.md. When a finding calls for a principle, say so in ordinary chat immediately, before the next dependent action. State the observation, name the principle, explain the connection and the adjustment. Apply it, verify the result and report it. Skip principle commentary for routine results. Do not wait for this reminder.';

function remind(event) {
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

    // Empty exclusive stamps coalesce concurrent commands. Check the preceding
    // interval too, so crossing a clock boundary cannot repeat a recent reminder.
    const key = createHash('sha256').update(event.session_id).digest('hex');
    const now = Date.now();
    const slot = Math.floor(now / interval);
    const dir = join(root, '.work', 'philosophy-moment');
    const file = n => join(dir, key + '-' + n);
    if (statSync(file(slot), { throwIfNoEntry: false })) return;
    const last = statSync(file(slot - 1), { throwIfNoEntry: false });
    if (last && now - last.mtimeMs < interval) return;
    mkdirSync(dir, { recursive: true });
    writeFileSync(file(slot), '', { flag: 'wx' });
    process.stdout.write(JSON.stringify({
        hookSpecificOutput: { hookEventName: name, additionalContext: instruction }
    }));
}

try {
    remind(JSON.parse(readFileSync(0, 'utf8').replace(/^\uFEFF/, '')));
} catch {
    // Concurrent winner, malformed input or unavailable storage. Never block work.
}
