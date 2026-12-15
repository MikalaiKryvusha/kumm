"""Replay the investment and shrine checks on two separate Desktop Play runs."""
from pathlib import Path
import re
import hashlib

ROOT = Path(__file__).resolve().parents[2] / ".work/komp112"
a,b = ROOT/"balance196", ROOT/"balance196b"


def money(log):
    return [tuple(map(int,x)) for x in re.findall(
        r"goldproof  OK Jensine investment=(\d+) playerGoldDelta=(\d+)",log)]


def verify(first, second):
    if first.count("dialogue invest OK Вложить 500 золотых в магазин") != 2:
        raise ValueError("Check investment actions")
    def ordered(log, *markers):
        cursor = 0
        for marker in markers:
            position = log.find(marker, cursor)
            if position < 0:
                raise ValueError(f"Missing or out of order: {marker}")
            cursor = position + len(marker)
    invest = "dialogue invest OK Вложить 500 золотых в магазин"
    total = "goldproof  OK Jensine investment=1000 playerGoldDelta=50363"
    ordered(first, "goldproof  OK Jensine investment=0 playerGoldDelta=51363",
            invest, "goldproof  OK Jensine investment=500 playerGoldDelta=50863",
            invest, total, "quicksave  OK", total, "quit  OK")
    ordered(second, "continue  OK", "confirmload  OK", total,
            "Активировать", "Дорожное святилище Аркея", "door  OK door",
            "balance  OK 4=40 8=186", total, "quit  OK")
    if not re.search(r"Text_ActionName\tАктивировать\n[^\n]*InfoText[^\n]*\tДорожное святилище Аркея", second):
        raise ValueError("Check shrine interaction prompt")
    rows = money(first)
    steps = [v for i,v in enumerate(rows) if i == 0 or v != rows[i-1]]
    if steps != [(0,51363),(500,50863),(1000,50363)]:
        raise ValueError(steps)
    if "quicksave  OK" not in first or "confirmload  OK" not in second or "dialogue invest" in second:
        raise ValueError("Check save/load")
    if set(money(second)) != {steps[-1]}:
        raise ValueError("Investment did not persist")
    before, after = second.split("door  OK door")
    hp = lambda text: [int(x) for x in re.findall(r"balance  OK 4=40 8=(\d+) ", text)]
    if "Дорожное святилище Аркея" not in before or hp(before)[-1]!=86 or hp(after)[:2]!=[186,186]:
        raise ValueError("Arkay health effect")


if __name__=="__main__":
    if (a/"game.txt").read_text()==(b/"game.txt").read_text():
        raise ValueError("Check independent sessions")
    for folder in (a,b):
        if hashlib.sha256((folder/"test_quicksave.sav").read_bytes()).hexdigest() != "1d9ae23110ec9af2691464be8703ea030eec9216ba9ed77712a9b4743912799d":
            raise ValueError("Wrong save")
    x,y=[(d/"weather.log").read_text("utf8") for d in (a,b)]
    verify(x,y)
    print("Two 500 deposits, 1000 after reload, Arkay 86 to 186")
    for old, edited in ((x,y.replace("investment=1000","investment=500")),
                        (x,y.replace("8=186 ","8=86 ")),
                        ("quicksave  OK\n"+x.replace("quicksave  OK",""),y),
                        (x,y.replace("confirmload  OK","")+"confirmload  OK")):
        try:
            verify(old,edited)
        except ValueError as exc:
            print("Control rejected",exc)
        else:
            raise ValueError("Mutation accepted")
