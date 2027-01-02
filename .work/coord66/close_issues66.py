"""KOMP 0.6.0 follow-up. show and test are offline. Run close only after release verification.
One coordinator at a time. Issue 46 stays open without a milestone. Evidence in TC_komp060_release.md.
"""
import shutil
import json
import subprocess as sp
import sys
from pathlib import Path

REPO = "MikalaiKryvusha/krinik-oblivion-mod-pack"
URL = f"https://github.com/{REPO}/releases/tag/v0.6.0"
HERE = Path(__file__).resolve().parent
DONE = {
    27: ("В снегопад и в Бруме пар идёт изо рта у героя и прохожих и клубится у ноздрей лошадей. После дождя и купания с героя стекают капли.",
         "Breath shows in falling snow and in Bruma for the player and passers-by and curls at the horses' nostrils. Drops run off the player after rain or a swim."),
    28: ("В игре встретили новых зверей, среди них снежного волка и матёрого кабана.", "We met the new animals in the game, a snow wolf and a large boar among them."),
    29: ("В форте Магия встретили фантома и призрачную гончую.", "We met a phantom and a spirit hound in Fort Magia."),
    30: ("На глубине живут молодые рыбы-убийцы, изредка попадаются гигантские. На мелководье у Имперского города встретили старого грязевого краба.",
         "Young slaughterfish live in deep water, giant ones are rare. We met an old mudcrab in the shallows by the Imperial City."),
    31: ("Проверили волков, медведей, крыс и кабанов: одни следят за героем и бросаются вблизи, другие убегают. Раненый зверь выходит из боя.",
         "We checked wolves, bears, rats and boars: some watch the player and charge up close, others run. A wounded animal leaves the fight."),
    32: ("Вдали от врат встретили скампов, даэдрота, дремору и даэдра-паука. В разгар Кризиса Обливиона такие встречи случаются чаще.",
         "We met scamps, a daedroth, a dremora and a spider daedra far from any gate. They appear more often at the height of the Oblivion Crisis."),
    33: ("Герой закрыл случайные врата, вернулся через игровую неделю и увидел на том же месте горящие. Он вошёл в них и вернулся в Сиродил.",
         "The player closed a random gate, came back a game week later and found it burning in the same place, went in and returned to Cyrodiil."),
    34: ("Племена крадут тотемы соседей по ночам, украденные тотемы видели в логове враждебного племени.",
         "Tribes steal each other's totems at night, and we saw stolen totems in the lair of an enemy tribe."),
    36: ("Задание «Пропавший алхимик» пройдено до конца, ключ открывает часовню и остаётся у героя.",
         "The quest about the missing alchemist can be finished, and its key opens the chapel and stays with the player."),
    37: ("Поместье «Хиллридж» и маяк Лейавина можно купить, ключи открывают двери, вещи в пяти проверенных хранилищах остаются на месте. Название над одной дверью постоялого двора Анвила осталось в #46.",
         "Hillridge Manor and the lighthouse of Leyawiin can be bought, their keys open the doors, and things stay in the five containers we checked. The missing name on one door of the Anvil inn stays in #46."),
    38: ("В Пеллс-Гейте видели ферму, пристань и кладбище.", "We saw the farm, the dock and the cemetery in Pell's Gate."),
    40: ("В Эльфийских садах видели цветы, свечи у статуи Дибеллы и вечерние огоньки светлячков.",
         "We saw the flowers, the candles at the statue of Dibella and the fireflies of the evening in the Elven Gardens."),
    41: ("Домик Уизера открыт, за стойкой стоит смотритель, во всех четырёх чашах у входа горит пламя.",
         "Wither's Lodge is open, its keeper stands behind the counter, and the flames burn in all four bowls at the entrance."),
    42: ("К югу от моста из Вейе нашли каменный алтарь. Отметки на карте и компасе у него нет.",
         "We found the stone altar south of the Weye bridge. It has no marker on the map or the compass."),
    45: ("Пять шкафов и сундуков в новых домах хранят вещи независимо от тайников Гильдии воров. Дневник и бюст принимают только настоящие тайники.",
         "Five cupboards and chests in the new houses keep things apart from the caches of the Thieves Guild. Only the real caches take the diary and the bust."),
    47: ("После разговора с Агни игра закрывается через меню паузы как обычно. Прежний сбой случился при завершении служебной командой разработчика, его причину мы не нашли.",
         "After the talk with Agni the game closes normally through the pause menu. The earlier fault happened on a quit by a developer command, and we did not find its cause."),
    48: ("У эля, мёда и пива разные рисунки в инвентаре на обоих языках. В торговле у Неруссы проверили все 19 строк.",
         "Ale, mead and beer have different pictures in the inventory in both languages. We checked all 19 rows of Nerussa's trade list."),
    50: ("На двух с половиной минутах пути вдоль берега у Имперского города кадров дольше 50 мс стало 6 вместо 24.",
         "On two and a half minutes of the shore road by the Imperial City, frames longer than 50 ms went from 24 to 6."),
    51: ("Камни снова видны в руинах. Герой берёт камень одним нажатием, а через несколько игровых дней вдали от руин камни возвращаются.",
         "The stones are visible in the ruins again. One press takes a stone, and the stones return after several game days away from the ruin."),
    52: ("С 24 декабря по 7 января ель стоит на площади Брумы, рундучок с подарками и письмом пополняется раз в год, вечером к ели приходят горожане.",
         "From December 24 through January 7 the tree stands on Bruma's square, the chest gets new gifts and a letter once a year, and townsfolk come in the evening."),
    53: ("Игра выдержала 80 быстрых загрузок под нагрузкой, по 40 подряд в двух запусках. Без исправления она закрывалась не позже третьей. В «Исправленной ванили» этого исправления нет, причину мы описали автору OblivionPerfFix.",
         "The game got through 80 quick loads under heavy load, 40 in a row in each of two sessions. Without the fix it closed by the third one. Fixed Vanilla does not have this fix. We described the cause to the author of OblivionPerfFix."),
}


def gh(*args, **more):
    done = sp.run(["gh", *map(str, args)], capture_output=True, text=True, encoding="utf-8", **more)
    if done.returncode:
        raise RuntimeError(f"gh {' '.join(map(str, args))[:100]}: {done.stderr.strip()[:200]}")
    return done.stdout


def body(number):
    ru, en = DONE[number]
    return f"Вышло в полной сборке [0.6.0]({URL}).\n\n{ru}\n\n---\n\nReleased in the Full edition of [0.6.0]({URL}).\n\n{en}\n"


def issue(n):
    return json.loads(gh("api", f"repos/{REPO}/issues/{n}"))


def commented(n, login):
    # The REST list is paginated, unlike a single issue view. Accept the old
    # script's exact text too, in case the changeover followed a lost reply.
    pages = json.loads(gh("api", "--paginate", "--slurp", f"repos/{REPO}/issues/{n}/comments?per_page=100"))
    for page in pages:
        for comment in page:
            text = comment["body"].replace("\r\n", "\n").strip()
            if comment["user"]["login"] == login and (marker(n) in text or text == body(n).strip()):
                return True
    return False


def marker(n):
    return f"<!-- komp-release-v0.6.0-issue-{n} -->"


def close():
    bash = Path(shutil.which("git")).resolve().parents[1] / "bin/bash.exe"
    sp.run([bash if bash.is_file() else "bash", HERE / "release66.sh", "verify"], check=True)
    release = json.loads(gh("api", f"repos/{REPO}/releases/tags/v0.6.0"))
    if release["tag_name"] != "v0.6.0" or release["draft"] is not False or release["prerelease"] is not False:
        raise SystemExit("v0.6.0 is not public, nothing is closed")
    login = json.loads(gh("api", "user"))["login"]
    for n in sorted(DONE):
        state = issue(n)["state"]
        if state == "closed":
            continue
        if state != "open":
            raise RuntimeError(f"unknown state of issue {n}")
        if not commented(n, login):
            gh("issue", "comment", n, "-R", REPO, "--body", body(n) + "\n" + marker(n))
            if not commented(n, login):
                raise RuntimeError(f"comment on issue {n} not confirmed")
        gh("issue", "close", n, "-R", REPO, "--reason", "completed")
        if issue(n)["state"] != "closed":
            raise RuntimeError(f"issue {n} still open")
        print(n, "closed", flush=True)
    remaining = issue(46)
    if remaining["state"] != "open":
        raise RuntimeError("46 should be open")
    if remaining["milestone"] is not None:
        gh("issue", "edit", 46, "-R", REPO, "--remove-milestone")
        remaining = issue(46)
    if remaining["state"] != "open" or remaining["milestone"] is not None:
        raise RuntimeError("46 must stay open without a milestone")
    print(46, "open, without a milestone")


def main(what):
    if what == "show":
        for n in sorted(DONE):
            print(f"== {n}\n{body(n)}\n{marker(n)}")
    elif what == "test":
        wanted = {i["number"] for i in json.loads((HERE.parent / "coord65/issues.json").read_text("utf8"))}
        if wanted != set(DONE) | {46} or not all(URL in body(n) and "—" not in body(n) for n in DONE):
            raise SystemExit("check the issue list and texts")
        print(len(DONE), "texts for", len(wanted), "open issues, 46 stays")
    elif what == "close":
        close()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(*sys.argv[1:])
