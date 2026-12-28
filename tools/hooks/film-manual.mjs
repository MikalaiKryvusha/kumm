// Both clients deliver the same field sheet. One completed read admits one capture.
import { createHash, randomUUID } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, renameSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('../../', import.meta.url));
const guide = join(root, 'manuals/cinematography/SHOOT.md');
const state = join(root, '.work/film-manual');
const digest = value => createHash('sha256').update(value).digest('hex');
const filmWords = /(?:видео|ролик|гиф|трейлер|синематик|кинематограф|красив\p{L}*\s+(?:кадр|съ[её]м)|прол[её]т|проезд камер|движени\p{L}* камер|сним\p{L}* (?:сцен|клип)|(?:снять|сними|снимай|пересними|снимем|отсним)\p{L}*[^.!?\n]{0,80}(?:красиво|камер|релизн|для показа)|\b(?:video|filming|film|cinematic|trailer|showreel|fly[- ]?through|flyover|dolly|tracking shot|gameplay capture|gif)\b)/iu;
const filmFile = /(?:^|[\/\s"'=])(?:cinema\w*|(?:komp[_-])?(?:menu[_-])?film\w*|sprint_film|show_sprint|komp_release_clip|komp_showcase|(?:shoot|record|capture)[_-](?:clip|video|trailer)|(?:[\w-]+[_-])?(?:flythrough|flyover|trailer|cinematic)(?:[_-]\w+)?|walk)\.(?:py|ps1|cjs|mjs|js|lua|sh)\b/i;
const reader = 'node tools/hooks/film-manual.mjs --read ';
const sheet = () => {
    const text = readFileSync(guide, 'utf8').trim();
    if (!text) throw new Error('Empty filming guide');
    return text;
};

function capture(command) {
    // Match invocations inside a hidden desktop wrapper, but leave inspections alone.
    return command.replaceAll('\\', '/').split(/[;\r\n]|\||&&/).some(line => {
        if (/^\s*(?:#|(?:git|rg|cat|type|Get-Content|Select-String|ffprobe|ls|echo|Write-Output)\s)/i.test(line)) return false;
        if (/\s(?:--help|--version|--dry-run)\s*$/i.test(line)) return false;
        if (/\bffmpeg(?:\.exe)?\b/i.test(line)) {
            if (/\s-f\s+(?:gdigrab|x11grab|avfoundation|dshow)\b/i.test(line)) return true;
            if (/\s-f\s+null\b/i.test(line) || /\s-i\s+(?:"[^"]+"|'[^']+'|\S+)\s*$/i.test(line)) return false;
            return /\.(?:gif|mp4|webm|mov)["']?\s*$/i.test(line);
        }
        if (/\bblender(?:\.exe)?\s+.*(?:^|\s)(?:-a|--render-anim)\b/i.test(line)) return true;
        if (/\b(?:session12\.py["']?\s+sprint|retake12\.py["']?\s+\S+\s+walk)\b/i.test(line)) return true;
        if (!/^\s*(?:&\s*)?(?:["']?(?:[^"'\n]*\/)?(?:python(?:\d+(?:\.\d+)?)?|py|node|bash|pwsh|powershell)(?:\.exe)?["']?\s|(?:["']?\.{0,2}\/)?[\w./-]+\.(?:py|ps1|sh)\b)/i.test(line)) return false;
        const script = filmFile.exec(line);
        if (!script) return /\b(?:film\.film|movie\.record|capture_video)\s*\(/i.test(line);
        const tail = line.slice(script.index + script[0].length).trim().replace(/^["']\s*/, '');
        if (/^(?:list|check|test|status|verify|page|put|out|clock|day|cost|age|place|scout|--dry-run)\b/i.test(tail)) return false;
        if (/walk\.py$/i.test(script[0])) return /\/coord12\/walk\.py\b/i.test(line) && !/\bcheck\b/i.test(tail);
        return true;
    });
}

// A test can produce a release picture without invoking any filming program.
// Keep the advice independent of the single-use capture receipt and allow recovery.
function gameplay(command) {
    const source = command.replaceAll('\\', '/');
    // The protected desk takes a JSON list of individual actions from Python stdin.
    // Inspect only the list, never log it or treat arbitrary file contents as commands.
    const inline = command.match(/^\s*jobs\s*=\s*json\.loads\(r?'''(\[.*\])'''\)/m);
    if (inline) {
        try {
            const jobs = JSON.parse(inline[1]);
            for (const job of jobs) {
                if (!Array.isArray(job)) continue;
                const [op, args] = job;
                if (['end', 'view', 'still'].includes(op)) return 'review';
                if (op === 'send' && Array.isArray(args) &&
                    /^(?:quit|wcam|quickload|kcscmd (?:coc|cow|player\.(?:moveto|positionworld)))\b/i.test(args.join(' '))) return 'review';
            }
        } catch { /* An incomplete command is not evidence that a scene was entered. */ }
    }
    for (const part of source.split(/[;\r\n]|\||&&/)) {
        const line = part.trim().replace(/^&\s*/, '').replaceAll('"', '').replaceAll("'", '');
        if (!/^(?:(?:\S+\/)?(?:python(?:\d+(?:\.\d+)?)?|py|pwsh|powershell|bash|node)(?:\.exe)?\s|\S+\.(?:py|ps1|sh)\b)/i.test(line)) continue;
        if (/(?:^|\s)--(?:help|version|dry-run)(?:\s|$)/i.test(line)) continue;
        if (/(?:^|[\s/])komp_run\.ps1\s+.*-Name\b/i.test(line)) return 'prepare';
        const call = line.match(/(?:^|[\s/])(?:komp_[\w-]+|stand|\.work\/coord\d+\/[\w-]+|scene)\.(?:py|ps1|sh)\s+(\S+)(.*)$/i);
        if (!call) continue;
        if (/^(?:start|open|launch|enter)$/i.test(call[1])) return 'prepare';
        if (/^(?:end|close|quit|still|view|quickload|wcam)$/i.test(call[1]) ||
            /^kcscmd$/i.test(call[1]) && /^\s+(?:coc|cow|player\.(?:moveto|positionworld))\b/i.test(call[2])) return 'review';
    }
    return 'skip';
}

function eventKind(ev) {
    if (ev.hook_event_name === 'UserPromptSubmit') return filmWords.test(ev.prompt || '') ? 'plan' : 'skip';
    if (ev.hook_event_name !== 'PreToolUse') return 'skip';
    const input = ev.tool_input ?? {};
    const file = String(input.file_path ?? input.path ?? '').replaceAll('\\', '/');
    const cmd = typeof input === 'string' ? input : input.command ?? input.cmd ?? input.patch ?? input.input ?? '';
    if (/(?:write|edit|apply_patch)/i.test(ev.tool_name)) {
        const paths = String(cmd).split('\n').filter(l => /^\*\*\* (?:Add|Update) File:/.test(l)).join(' ');
        return filmFile.test(file + ' ' + paths.replaceAll('\\', '/')) ? 'plan' : 'skip';
    }
    if (/(?:^|__)(?:record_video|capture_video|record_gameplay|film_scene)$/i.test(ev.tool_name)) return 'capture';
    if (!/^(?:bash|shell|shell_command|powershell|exec_command|terminal|local_shell)$/i.test(ev.tool_name)) return 'skip';
    if (typeof cmd !== 'string') return 'skip';
    return capture(cmd) ? 'capture' : gameplay(cmd);
}

function consume(key, text) {
    const file = join(state, key);
    if (!existsSync(file)) return false;
    // A rename claims the receipt atomically even if two tools start together.
    const claimed = file + '.used';
    try { renameSync(file, claimed); }
    catch (e) { if (e.code === 'ENOENT') return false; throw e; }
    return readFileSync(claimed, 'utf8') === digest(text);
}

function answer(ev) {
    const kind = eventKind(ev);
    if (kind === 'skip') return;
    if (kind === 'prepare' || kind === 'review') {
        const message = kind === 'prepare'
            ? 'К какому пункту заметок о выпуске подходит проверка? Заранее выбери ракурс и формат. Движение запиши плавно в этом же прогоне. Проверь настройки Николая и лучи.'
            : 'Пока сцена доступна, оцени кадр или ролик для заметок о выпуске. Видна ли перемена, красивы ли свет и композиция, читается ли на телефоне? При необходимости поправь ракурс сейчас.';
        return {hookEventName:ev.hook_event_name, additionalContext:message +
            ' Правило 4. В отчёте оставь Media: пункт, исходник и выбор или причину отказа и ближайшую подходящую проверку. Аварийный выход и восстановление не задерживай.'};
    }
    const session = ev.session_id || process.env.CODEX_THREAD_ID || process.env.CLAUDE_CODE_SESSION_ID;
    const key = session && digest(JSON.stringify([session, ev.agent_id || '']));
    const hookEventName = ev.hook_event_name;
    let text;
    try {
        text = sheet();
        if (kind === 'capture' && key && consume(key, text)) return;
        if (hookEventName === 'UserPromptSubmit' && key) consume(key, text);
    } catch (e) {
        const message = 'KUMM: невозможно проверить чтение manuals/cinematography/SHOOT.md. ' + e.message;
        return kind === 'capture' ? {hookEventName, permissionDecision:'deny', permissionDecisionReason:message}
                                  : {hookEventName, additionalContext:message};
    }
    const instruction = 'Перед каждой съёмкой перечитай руководство. Назови открытие для зрителя, начало и конец плана, цель движения, хронометраж и условие отбраковки.';
    const command = key ? '\nИз корня KUMM выполни отдельно: ' + reader + key : '';
    if (kind === 'capture' && key) {
        return {hookEventName, permissionDecision:'deny', permissionDecisionReason:instruction + command +
            '\nПосле чтения повтори команду съёмки. Один запуск может включать серию дублей.'};
    }
    return {hookEventName, additionalContext:instruction + command + '\n\n' + text};
}

if (process.argv[2] === '--read') {
    const key = process.argv[3];
    if (!/^[a-f0-9]{64}$/.test(key || '')) throw new Error('Use the session key from the filming hook');
    const text = sheet();
    process.stdout.write(text + '\n', error => {
        if (error) throw error;
        mkdirSync(state, {recursive:true});
        const tmp = join(state, randomUUID());
        writeFileSync(tmp, digest(text), {flag:'wx'});
        renameSync(tmp, join(state, key));
    });
} else {
    const ev = JSON.parse(readFileSync(0, 'utf8').replace(/^\uFEFF/, ''));
    const hookSpecificOutput = answer(ev);
    if (hookSpecificOutput) process.stdout.write(JSON.stringify({hookSpecificOutput}));
}
