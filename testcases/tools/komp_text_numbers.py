"""The numbers in our Russian texts against those in the English ones: «three elixirs» here and «1 Elixir» there is an order the player brews twice for nothing. Bug 349.

  komp_text_numbers.py [FOLDER]        every {"en": ..., "ru": ...} in the json files below the folder, by default the translation of the pack. Exit 1 when a pair differs
  komp_text_numbers.py EN.json RU.json two tables {key: text}, for the tables of a composed pack, everything that differs is printed
  komp_text_numbers.py selftest        the order of bug 349 and five harmless pairs

Work: one read of the files, no game. 16554 texts in about 3 s.
GAP: a number that is right in both texts and wrong in the script is not seen here, .work/audit77 compares the twenty orders with the compiled script.
[TESTED: 2027-01-02 · found order 13 of MagesGuildInfinitum and nothing else in the sources of d58 · testcases/reports/2027-01-02_coord74.md#numbers]
"""
import json
from pathlib import Path
import re
import sys

SOURCES = Path(__file__).resolve().parents[2] / ".work/ft_060_d16/tools/pack040/KrinikOblivionRussianLocalisation"
ENGLISH = {"zero": 0, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "twenty": 20, "thirty": 30,
           "forty": 40, "fifty": 50, "hundreds?": 100, "thousands?": 1000, "both": 2, "twice": 2, "second": 2, "third": 3}
RUSSIAN = {0: "н[уо]л[ьяею]м?", 2: "дв(?:а|е|ух|ум|умя)|двое|двоих|об[ае]|обоих|обеих|дважды|втор[оы]\\w+", 3: "три|тр[её]х|тр[её]м|тремя|трое|троих|трижды|трет[ьи]\\w*",
           4: "четыр(?:е|[её]х|[её]м|ьмя)|четверо", 5: "пят(?:ь|и|ью)|пятеро", 6: "шест(?:ь|и|ью)", 7: "сем(?:ь|и|ью)", 8: "вос(?:емь|ьми|емью)", 9: "девят(?:ь|и|ью)",
           10: "десят(?:ь|и|ью|ок|ка)", 11: "одиннадцат(?:ь|и)", 12: "двенадцат(?:ь|и)|дюжин\\w*", 20: "двадцат(?:ь|и)", 30: "тридцат(?:ь|и)", 40: "сорока?",
           50: "пятьдесят|пятидесяти", 100: "сто|ста|сотн\\w*", 1000: "тысяч\\w*"}
# Read on 2 January 2027, the Russian words say the same without the number.
KNOWN = {"MagesGuildInfinitum.json/strings/LOC_SC_aaElixirCraftingScript_L14_3", "MagesGuildInfinitum.json/strings/LOC_FN_InfiniteRobeRewardQuest",
         "trials/LI_EmpireHeart.json/fields/00B20A_BOOK_DESC_0"}


def numbers(text, russian):
    """Every number of a text but the one, «a» and «один» are written and left out at will. The Nine are gods."""
    plain = re.sub(r"<[^>]*>|\{[^}]*\}|%[\w.]+", " ", text)
    plain = re.sub(r"\b(?:Девят(?:ь|и|ью)|Nine)\b", " ", plain)
    out = [x.replace(" ", "").replace(",", "") for x in re.findall(r"\d+(?:[ ,]\d{3})*(?:\.\d+)?", plain)]
    low = plain.lower()
    for number, words in RUSSIAN.items() if russian else ((n, w) for w, n in ENGLISH.items()):
        out += [str(number)] * len(re.findall(rf"\b(?:{words})\b", low))
    return sorted(x for x in out if x != "1")


def pairs(folder):
    def walk(o, where):
        if isinstance(o, dict):
            if isinstance(o.get("en"), str) and isinstance(o.get("ru"), str):
                yield where, o["en"], o["ru"]
            for k, v in o.items():
                yield from walk(v, f"{where}/{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o):
                yield from walk(v, f"{where}/{i}")
    for file in sorted(folder.rglob("*.json")):
        yield from walk(json.loads(file.read_bytes()), file.relative_to(folder).as_posix())


def differing(rows):
    for key, en, ru in rows:
        a, b = numbers(en, False), numbers(ru, True)
        if a != b and key not in KNOWN:
            yield key, a, b, en, ru


def selftest():
    wrong = ("order 13", "The Bravil Mages Guild has ordered 1 Blue Elixir.", "Гильдия магов Бравила заказала три синих эликсира.")
    right = [("a", wrong[1], "Гильдия магов Бравила заказала один синий эликсир."), ("b", "I need three Green Elixirs.", "Нужны 3 зелёных эликсира."),
             ("c", "Return with 2,000 gold.", "Вернитесь с 2 000 золотых."), ("d", "The blinding fury of the Divines.", "Гнев Девяти."),
             ("e", "Both boxes, <font size=12>{0} of them</font>.", "Оба ящика, <font size=14>{1} из них</font>.")]
    found = [row[0] for row in differing([wrong, *right])]
    assert found == ["order 13"], found
    print("selftest: the order is found, five harmless pairs are not")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["selftest"]:
        selftest()
        sys.exit()
    if len(args) == 2:
        en, ru = (json.loads(Path(p).read_bytes()) for p in args)
        rows = [(k, en[k], ru[k]) for k in sorted(en.keys() & ru.keys()) if isinstance(en[k], str) and isinstance(ru[k], str)]
    else:
        rows = list(pairs(Path(args[0]) if args else SOURCES))
    assert rows, "no text in both languages was found"
    bad = list(differing(rows))
    for key, a, b, en, ru in bad:
        print(key, a, b, "\n   EN", en.replace("\n", " ")[:400], "\n   RU", ru.replace("\n", " ")[:400])
    print(f"texts {len(rows)}, numbers differ in {len(bad)}")
    sys.exit(bool(bad))
