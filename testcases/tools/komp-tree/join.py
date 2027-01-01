"""Puts a table into its script and writes one file for lua_once.py: join.py OUT.lua [gifts]   dress.lua with table.lua, or gifts.lua with gifts_table.lua"""
import sys
from pathlib import Path

T = Path(__file__).resolve().parent
code, table, mark = ("gifts.lua", "gifts_table.lua", "--GIFTS--") if sys.argv[2:] == ["gifts"] else ("dress.lua", "table.lua", "--TABLE--")
code = (T/code).read_text("utf8")
assert code.count(mark) == 1
rows = " ".join(row.strip() for row in (T/table).read_text("utf8").splitlines() if not row.startswith("--")).replace(", ", ",")
Path(sys.argv[1]).write_text(code.replace(mark, rows), "utf8", newline="\n")
