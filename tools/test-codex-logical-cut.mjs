import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { randomUUID } from 'node:crypto';
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const hook = fileURLToPath(new URL('../.kaif/hooks/codex-context.mjs', import.meta.url));
const root = mkdtempSync(join(tmpdir(), 'kaif-codex-logical-cut-'));

function thread(used) {
  const id = randomUUID();
  const cwd = join(root, id);
  const transcript = join(cwd, `rollout-fixture-${id}.jsonl`);
  mkdirSync(join(cwd, '.kaif'), { recursive: true });
  writeFileSync(join(cwd, '.kaif', 'kaif.json'), '{}');
  writeFileSync(transcript, [
    { type: 'session_meta', payload: { id, cwd } },
    { type: 'event_msg', payload: { type: 'token_count', info: {
      last_token_usage: { total_tokens: used }, model_context_window: 100000,
    } } },
  ].map(row => JSON.stringify(row) + '\n').join(''));

  function run(args, event) {
    const result = spawnSync(process.execPath, [hook, ...args], {
      cwd, env: { ...process.env, CODEX_THREAD_ID: id }, encoding: 'utf8',
      input: event ? JSON.stringify({ cwd, session_id: id, transcript_path: transcript, ...event }) : undefined,
    });
    assert.equal(result.error, undefined);
    assert.equal(result.stderr, '');
    return { status: result.status, output: result.stdout.trim() };
  }
  return {
    event(hook_event_name, extras) {
      const { status, output } = run([], { hook_event_name, ...extras });
      assert.equal(status, 0);
      return output ? JSON.parse(output) : {};
    },
    command(mode) { return run([mode]); },
  };
}

try {
  assert.deepEqual(thread(80000).event('Stop'), {});

  const idle = thread(80001);
  assert.match(idle.event('PostToolUse').hookSpecificOutput.additionalContext, /logical cut/);
  assert.equal(idle.command('--measure').status, 1);
  assert.equal(idle.event('Stop').decision, 'block');
  assert.match(idle.command('--measure').output, /end-chat-soft/);
  assert.equal(idle.command('--measure').status, 0);
  assert.equal(idle.command('--measure-force').status, 1);
  assert.match(idle.event('Stop').reason, /handover is pending/);

  const active = thread(84000);
  assert.match(active.event('PostToolUse').hookSpecificOutput.additionalContext, /logical cut/);
  assert.equal(active.command('--measure').status, 1);
  assert.equal(active.command('--loop-on').status, 0);
  assert.match(active.event('Stop').reason, /Continue the authorized/);
  assert.equal(active.command('--measure').status, 1);

  const stopped = thread(84000);
  stopped.event('UserPromptSubmit', { prompt: 'stop' });
  assert.match(stopped.event('Stop').stopReason, /stopped by the owner/);

  const automatic = thread(85000);
  assert.match(automatic.event('Stop').reason, /Start \$end-chat-soft now/);
  assert.equal(automatic.command('--measure').status, 0);
  console.log('Codex logical-cut Stop: all cases passed');
} finally {
  rmSync(root, { recursive: true, force: true });
}
