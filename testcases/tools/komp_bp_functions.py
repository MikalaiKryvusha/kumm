"""The functions of a blueprint of Oblivion Remastered and what each one calls, from the files, no game run.

komp_bp_functions.py <file.uasset> ... [--only <regex on the function name>] [--tree]

The .uasset comes out of the game's archive with `retoc to-legacy --no-shaders --filter <name>`. UAssetGUI turns it into JSON beside the file, one
copy at a time on this machine, so a running one stops the tool. A line is: function, its parameters, the functions and variables its code names in the
order of the code. An event graph is one big function, `ExecuteUbergraph_…`, the small events only enter it at a number, which is printed too.
--code prints the statements one by one, calls with their arguments, best for one function with --only. Jumps name a byte of the code. The statements
stand in the order of the bytes, so the parts of an event graph follow each other in the order of the numbers its events enter at.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess

GUI = "D:/work/ai_sandbox/_tools/UAssetGUI/UAssetGUI.exe"
MAPPINGS = "OblivionRemasteredRun51"


def load(file):
    out = file.with_suffix(".json")
    if not out.exists():
        if "UAssetGUI" in subprocess.run(["tasklist"], capture_output=True, text=True, errors="replace").stdout:
            raise SystemExit("UAssetGUI is running for somebody else, wait")
        subprocess.run([GUI, "tojson", str(file), str(out), "VER_UE5_3", MAPPINGS], timeout=300, check=True)
    return json.loads(out.read_text("utf-8-sig"))


class Asset:
    def __init__(self, data):
        self.data = data

    def name(self, index):
        """An object by its package index: below zero an import, above an export."""
        if not isinstance(index, int) or index == 0:
            return "" if index == 0 else str(index)
        row = self.data["Imports"][-index - 1] if index < 0 else self.data["Exports"][index - 1]
        return row["ObjectName"]

    def words(self, x):
        """The names in the code in their order."""
        if isinstance(x, list):
            for v in x:
                yield from self.words(v)
        elif isinstance(x, dict):
            kind = x.get("$type", "").split(".")[-1].split(",")[0]
            if "StackNode" in x:
                yield self.name(x["StackNode"]) + "()"
            if "VirtualFunctionName" in x:
                yield str(x["VirtualFunctionName"]) + "()"
            if kind in ("EX_InstanceVariable", "EX_LetValueOnPersistentFrame", "EX_DefaultVariable") or "Path" in x:
                path = (x.get("Path") or (x.get("New") or {}).get("Path")) if isinstance(x.get("Path") or (x.get("New") or {}), (dict, list)) else None
                if path:
                    yield "." + ".".join(map(str, path))
            if kind == "EX_IntConst":
                yield str(x.get("Value"))
            if kind in ("EX_StringConst", "EX_NameConst"):
                yield repr(x.get("Value"))
            for k, v in x.items():
                if k not in ("$type", "Path"):
                    yield from self.words(v)

    def say(self, x):
        """One expression as text."""
        if not isinstance(x, dict):
            return str(x)
        kind = x.get("$type", "").split(".")[-1].split(",")[0].removeprefix("EX_")
        inner = [v for v in x.values() if isinstance(v, dict) and "EX_" in v.get("$type", "")]
        if "StackNode" in x or "VirtualFunctionName" in x:
            what = self.name(x["StackNode"]) if "StackNode" in x else x["VirtualFunctionName"]
            return f"{what}({', '.join(map(self.say, x.get('Parameters') or []))})"
        if kind in ("Context", "Context_FailSilent", "ClassContext"):
            return self.say(x.get("ObjectExpression")) + "." + self.say(x.get("ContextExpression"))
        if kind.endswith("Variable"):
            return self.path(x.get("Variable"))
        if kind in ("Jump", "JumpIfNot", "PushExecutionFlow", "PopExecutionFlowIfNot", "ComputedJump"):
            return f"{kind} {x.get('CodeOffset', x.get('PushingAddress', ''))} " + " ".join(map(self.say, inner))
        if kind.startswith("Let"):
            left = "" if len(inner) > 1 else self.path(x.get("Value") or x.get("DestinationProperty")) + " = "
            return left + " = ".join(map(self.say, inner))
        if kind == "StructMemberContext":
            return " ".join(map(self.say, inner)) + "." + self.path(x.get("StructMemberExpression"))
        if kind == "ObjectConst":
            return self.name(x.get("Value"))
        if not inner and "Value" in x and not isinstance(x["Value"], (dict, list)):
            return repr(x["Value"])
        named = x.get("FunctionName") or ""
        return f"{kind}({' '.join([str(named)] * bool(named) + list(map(self.say, inner)))})" if inner or named else kind

    @staticmethod
    def path(x):
        return ".".join(map(str, ((x or {}).get("New") or {}).get("Path") or ["?"]))

    def functions(self):
        for e in self.data["Exports"]:
            if "FunctionExport" in e.get("$type", ""):
                parameters = [p.get("Name") for p in e.get("LoadedProperties") or [] if "CPF_Parm" in str(p.get("PropertyFlags"))]
                yield e["ObjectName"], parameters, e.get("ScriptBytecode") or []


def short(words):
    out = []
    for w in words:
        if not out or out[-1] != w:
            out.append(w)
    return " ".join(w for w in out if not re.match(r"\.(CallFunc|K2Node|Temp)_", w))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--only", default="")
    parser.add_argument("--code", action="store_true")
    args = parser.parse_args()
    for file in args.files:
        asset = Asset(load(file))
        print("==", file.stem)
        for name, parameters, code in asset.functions():
            if re.search(args.only, name, re.I):
                print(f"  {name}({', '.join(map(str, parameters))}):", "".join("\n      " + asset.say(s) for s in code) if args.code else short(asset.words(code)))


if __name__ == "__main__":
    main()
