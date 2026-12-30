"""Read a KOMP Feedback ZIP without extracting or echoing private text."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
import zipfile
import zlib


MAX_MEMBER = 768 * 1024
CLOCK = r"\d{4}-\d\d-\d\d[ T]\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-]\d\d:\d\d)?"
SOURCES = {"summary.txt": "summary", "feedback.txt": "feedback",
           "pack/plugins.txt": "plugins", "mods/perffix.log": "perffix_log",
           "mods/mainspring.log": "mainspring_log", "game/oblivion.log": "game_log",
           "mods/ue4ss.log": "ue4ss_log", "game/obse64.log": "obse_log"}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def role(name):
    if re.fullmatch(r"crash/oblivionperffix-crash[^/]*\.txt", name):
        return "perffix"
    if re.fullmatch(r"crash/crash-[^/]+\.txt", name):
        return "mainspring"
    if re.fullmatch(r"crashes/[1-3]\.txt", name):
        return "short"
    return SOURCES.get(name)


def members(path):
    """Bound even the total central directory input. Return roles, never member paths."""
    require(path.stat().st_size <= 16*1024*1024, "archive size limit")
    seen = set()
    with zipfile.ZipFile(path) as archive:
        entries = archive.infolist()
        require(len(entries) <= 64 and sum(e.file_size for e in entries) <= 12*1024*1024,
                "archive expansion limit")
        for info in entries:
            name = info.filename.casefold()
            require(name not in seen and "\\" not in name and ":" not in name and
                    not name.startswith("/") and ".." not in name.split("/") and
                    not info.flag_bits & 1 and info.file_size <= MAX_MEMBER,
                    "ambiguous, encrypted or oversized member")
            seen.add(name)
            kind = role(name)
            if not kind:
                continue
            with archive.open(info) as stream:
                raw = stream.read(MAX_MEMBER+1)
            require(len(raw) == info.file_size, "incomplete member")
            try:
                text = raw.decode("utf-8-sig")
            except UnicodeError:
                raise ValueError("invalid text encoding") from None
            require(not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", text), "binary member")
            yield kind, text.replace("\r\r\n", "\n").replace("\r\n", "\n").replace("\r", "\n")


def receipt(text):
    require(text.split("\n", 1)[0].strip() == "Krinik Oblivion Mod Pack", "unknown summary")
    fields = {}
    for key, pattern in (("profile", "full|fixed"), ("language", "ru|en"),
                         ("version", r"\d{1,10}\.\d{1,10}(?:\.\d{1,10})?(?:-RC\.?[1-9]\d*)?"),
                         ("UTC", CLOCK)):
        values = re.findall(rf"^{key}:[ \t]*(.*)$", text, re.I | re.M)
        if values:
            require(len(values) == 1 and re.fullmatch(pattern, values[0], re.I), "invalid receipt field")
            fields[key] = values[0]
    if "UTC" in fields:
        stamp = datetime.fromisoformat(fields["UTC"])
        require(stamp.tzinfo == timezone.utc, "invalid collection time")
    return fields


def clock(text, label, local_zone):
    stamps = re.findall(rf"^{label}:[ \t]*({CLOCK})(?=,|[ \t]*$)", text, re.M | re.I)
    if not stamps:
        return None
    require(len(stamps) == 1, "ambiguous fault time")
    stamp = datetime.fromisoformat(stamps[0])
    if not stamp.tzinfo:
        stamp = stamp.replace(tzinfo=local_zone)
    return stamp.astimezone(timezone.utc) if stamp.tzinfo else stamp


def fault_kind(line):
    if re.search(r"GPU crash|0x0*8000\b|GPUCrash", line, re.I):
        return "GPU"
    if re.search(r"access[ _]violation|0xC0000005\b", line, re.I):
        return "AV"
    return "other"


def crash(kind, text, zone):
    def field(pattern):
        values = set(re.findall(pattern, text, re.M | re.I))
        require(len(values) <= 1, "conflicting crash fields")
        return int(values.pop()) if values else None

    if kind == "perffix":
        pid = field(r"^process:[ \t]*pid[ \t]+(\d{1,10})\b")
        frame = field(r"^[ \t]*[+-]?[\d.]+[ \t]+f(\d{1,12})[ \t]+fault\b")
        stamp = clock(text, "local time", zone)
        label = "what"
    else:
        pid = field(r"^session:.*?\bprocess[ \t]+(\d{1,10})\b")
        frame = field(r"^when:.*?,[ \t]*frame[ \t]+(\d{1,12})\b")
        stamp = clock(text, "when", zone)
        label = "exception"
    summary = re.search(rf"^{label}:[ \t]*(.+)$", text, re.M | re.I)
    return dict(writer=kind, pid=pid, frame=frame, time=stamp,
                kind=fault_kind(summary[1] if summary else ""))


def same_event(left, right):
    """Bind the fault, not the SDK start. Never assume the host's local timezone."""
    a, b = left["time"], right["time"]
    return (left["pid"] == right["pid"] and left["frame"] == right["frame"]
            and left["kind"] == right["kind"] != "other" and a.tzinfo == b.tzinfo
            and abs((a-b).total_seconds()) <= 1)


MOD = re.compile(r"(?:oblivionremastered/binaries/win64/)?(obse/plugins|mspr/mods)/([^/:\[\]]+\.dll)")
MODULE = re.compile(r"^\s*([^/\\\[\]]+?\.dll)(?:\s+\(opf\))?\s+"
                    r"\[game:\s*([^\]]+)\]\s+0x[0-9a-f]+\s+size\s+0x[0-9a-f]+\b")


def normalized(path):
    return path.strip().replace("\\", "/").casefold()


def module_signals(kind, text, pid, details):
    """Distinguish log loads and system mentions from a writer's actual crash module rows."""
    snapshot, ids, in_modules, rejected = set(), set(), False, 0
    for raw in text.splitlines():
        line = raw.casefold()
        if kind.endswith("_log"):
            found = {int(i) for i in re.findall(r"\b(?:pid|process(?: id)?)[:= ]+(\d{1,10})\b", line)}
            if found:
                ids.update(found - {0})
                pid = next(iter(found)) if len(found) == 1 else None
        elif line.strip().startswith("modules (name [where:"):
            in_modules = True
        names = set(re.findall(r"(?<![\w.-])([\w.-]+\.dll)\b", line))
        if not names:
            continue
        row = details[pid or 0]
        system = names & {"kernelbase.dll", "kernel32.dll", "ntdll.dll", "user32.dll", "ucrtbase.dll"}
        if re.search(r"\[(?:system|windows)(?:\]|:)|[/\\]system32[/\\]", line):
            system = names
        row["system"].update(system)
        row["mentions"].update(names - system)
        if kind.endswith("_log"):
            if re.search(r"\b(?:loaded|registered)\b", line) and not re.search(
                    r"\b(?:not|failed|error|unable)\b", line):
                row["loads"].update(names - system)
            continue
        if not in_modules or "[game:" not in line:
            continue
        match = MODULE.match(line)
        if not match:
            rejected += 1
            continue
        path = normalized(match[2])
        mod = MOD.fullmatch(path)
        if path.rsplit("/", 1)[-1] != match[1].strip():
            rejected += 1
        elif mod:
            snapshot.add(path)
    return snapshot, sorted(ids), rejected


def crash_mods(group, known):
    paths = set().union(*(row["mods"] for row in group))
    result = dict(observed=len(paths), coverage="partial" if paths else "unavailable",
                  rejected_rows=sum(row["rejected"] for row in group), extra_dll_count=None)
    if paths and known is not None:
        extra = paths - known
        result.update(extra_dll_count=len(extra),
                      extra_by_loader=dict(Counter(MOD.fullmatch(p)[1].split("/")[0] for p in extra)))
    return result


def correlate(reports, known):
    complete, incomplete, groups = [], [], []
    for row in reports:
        if not row["pid"] or row["frame"] is None or row["time"] is None:
            incomplete.append(row["kind"])
        else:
            complete.append(row)
    for row in sorted(complete, key=lambda r: r["time"].isoformat()):
        # Enforce the window against every member, avoiding chained near-matches.
        matches = [group for group in groups if all(same_event(row, m) for m in group)]
        if len(matches) == 1:
            matches[0].append(row)
        else:
            groups.append([row])
    result = []
    for group in groups:
        first = group[0]
        result.append(dict(kind=first["kind"], pid=first["pid"], frame=first["frame"],
                           crash_mods=crash_mods(group, known),
                           time=first["time"].isoformat(), writers=dict(Counter(r["writer"] for r in group))))
    return result, dict(Counter(incomplete))


def profile(catalog, summary, voice):
    require(summary.get("version") == catalog["release"], "release mismatch or missing receipt")
    matches = [p for p in catalog["profiles"] + catalog.get("voiceVariants", [])
               if (p["id"], p["language"]) == (summary.get("profile"), summary.get("language"))
               and (voice is None or p["voice"] == voice)]
    require(len(matches) == 1, "missing or ambiguous catalog profile, specify --voice")
    selected = matches[0]
    known = {normalized(catalog["artifacts"][k]["path"]) for k in selected["artifacts"]}
    return {p for p in known if MOD.fullmatch(p)}, [s.casefold() for s in selected["plugins"]]


def plugin_order(text, expected):
    actual = []
    for line in text.splitlines():
        item = line.strip()
        if not item or item.startswith(("#", ";")):
            continue
        item = item.removeprefix("*").strip().casefold()
        require(re.fullmatch(r"[^\\/:*?\x00]+\.(?:esp|esm|esl)", item), "invalid plugin list")
        actual.append(item)
    require(actual and expected and len(set(expected)) == len(expected), "unusable plugin order")
    seen, wanted = set(actual), set(expected)
    boundary = min(len(actual), len(expected)) + 1 if len(actual) != len(expected) else None
    return dict(exact=actual == expected, observed=len(actual), expected=len(expected),
                missing_positions=[i for i, n in enumerate(expected, 1) if n not in seen],
                extra_positions=[i for i, n in enumerate(actual, 1) if n not in wanted],
                duplicates=len(actual)-len(seen),
                first_difference=next((i for i, (a, b) in enumerate(zip(actual, expected), 1)
                                       if a != b), boundary))


def analyze(path, catalog=None, voice=None, offset=None):
    zone = None
    if offset is not None:
        require(re.fullmatch(r"[+-](?:0\d|1\d|2[0-3]):[0-5]\d", offset), "invalid offset")
        zone = datetime.fromisoformat("2000-01-01T00:00:00"+offset).tzinfo
    sources, processes, undated = Counter(), {}, Counter()
    summary, plugins, note = None, None, False
    detailed = []
    details = defaultdict(lambda: defaultdict(set))
    for kind, text in members(path):
        sources[kind] += 1
        if kind == "summary":
            summary = receipt(text)
        elif kind == "feedback":
            note = bool(text.strip())
        elif kind == "plugins":
            plugins = text
        elif kind == "short":
            undated[fault_kind(text)] += 1
        elif kind in ("perffix", "mainspring"):
            row = crash(kind, text, zone)
            row["mods"], _, row["rejected"] = module_signals(kind, text, row["pid"], details)
            detailed.append(row)
        elif kind.endswith("_log"):
            _, processes[kind], _ = module_signals(kind, text, None, details)
    require(summary is not None, "missing KOMP summary")
    known, expected = profile(catalog, summary, voice) if catalog is not None else (None, None)
    events, incomplete = correlate(detailed, known)
    modules = {str(pid or "unbound"): dict(system_mentions=len(info["system"]),
                                            other_mentions=len(info["mentions"]),
                                            registered_loads=len(info["loads"]))
               for pid, info in sorted(details.items())}
    result = dict(summary=summary, feedback_present=note, sources=dict(sources),
                  log_pids=processes, events=events, counts=dict(Counter(e["kind"] for e in events)),
                  incomplete=incomplete, modules_by_pid=modules,
                  undated_short=dict(undated), compared=False)
    if catalog is not None:
        result.update(compared=True,
                      plugins=plugin_order(plugins, expected) if plugins is not None else None)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--catalog", type=Path)
    parser.add_argument("--voice")
    parser.add_argument("--offset", help="Local log offset, for example +03:00")
    args = parser.parse_args()
    try:
        catalog = json.loads(args.catalog.read_bytes()) if args.catalog else None
        report = analyze(args.archive, catalog, args.voice, args.offset)
    except (OSError, ValueError, KeyError, TypeError, IndexError, RuntimeError, EOFError,
            zipfile.BadZipFile, zlib.error):
        print("Cannot verify archive, receipt or selected catalog.", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
