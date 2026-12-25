"""The pictures of things as a player sees them: some things of each kind in the bag of the hero, one 4K still of every tab. [NOT-TESTED]

  komp_bag_look.py list                    no game: the things, read from Oblivion.esm, and the picture each record asks for
  komp_bag_look.py inside <run folder> [<tab>,...]     in the open game behind komp_hidden.py --join. The bag is emptied, the hero of a test save

A PASS means that the row of the thing names the picture of its record, a ring that of its model. How it looks is for the eye, the stills are bag_<tab>.webp in the run folder.
The pack KrinikOblivionIcons keeps the names of the game, so the name does not say whose drawing it is.
"""
from pathlib import Path
import runpy
import sys
import time

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE / "komp-mods045")]
ESM = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm")
# tab of the page: (how often the page is turned to come here from the one before, [(kind of record, words of the editor's name)])
TABS = {
    "weapons": (0, [("WEAP", "ironbow steelbow elvenbow glassbow daedricbow steellongsword daedricclaymore glassdagger ebonymace dwarvenwaraxe")]),
    "shields": (1, [("ARMO", "ironshield steelshield dwarvenshield elvenshield orcishshield ebonyshield glassshield daedricshield furshield leathershield")]),
    "rings": (0, [("CLOT", "silver gold copper jade ebony brass")]),
    "apparatus": (1, [("APPA", "alembic retort calcinator mortar")]),
    "glass": (1, [("MISC", "hourglass crystalball silverglass metalgoblet silverpitcher pewterplate skull")]),
}


def things():
    """{tab: {form: (name, picture)}}. Nothing with a script, such a thing may do something of its own. Of the rings one of each model that begins with the word, ring_pictures.py gives them their picture by the model."""
    file = runpy.run_path(str(KUMM / ".work/ft_047/tools/pack050/plugin_file.py"))
    raw, kinds = ESM.read_bytes(), {kind for _, rows in TABS.values() for kind, _ in rows}
    first = at = 20 + int.from_bytes(raw[4:8], "little")
    found = {k: [] for k in kinds}
    while at < len(raw):                        # the groups that are asked for alone, the world is most of the file
        size, kind = int.from_bytes(raw[at + 4:at + 8], "little"), raw[at + 8:at + 12].decode("latin1")
        if kind in kinds:
            for r in file["walk"](raw[:first] + raw[at:at + size], ESM.name):
                v = {t: x.rstrip(b"\0").decode("cp1252", "replace").replace("\\", "/") for t, x, _ in file["fields"](r.body) if t in (b"EDID", b"ICON", b"FULL", b"MODL", b"SCRI")}
                if r.tag.decode("latin1") == kind and v.get(b"ICON") and v.get(b"FULL") and b"SCRI" not in v and not v[b"EDID"].lower().startswith(("test", "se", "arena")):
                    found[kind].append((f"{r.form[1]:08X}", v[b"EDID"].lower(), v[b"FULL"], v[b"ICON"].lower(), v.get(b"MODL", "").lower().rpartition("/")[2]))
        at += size
    out = {}
    for tab, (_, rows) in TABS.items():
        out[tab], seen = {}, set()
        for kind, words in rows:
            for word in words.split():
                for form, edid, name, icon, model in found[kind]:
                    ring = model.startswith("ring" + word) and "/ring/" in icon
                    if (ring if kind == "CLOT" else word in edid) and (model if ring else icon) not in seen:
                        seen.add(model if ring else icon)
                        folder, _, last = icon.removesuffix(".dds").rpartition("/")
                        picture = model.removesuffix(".nif") if ring else last
                        out[tab][form] = name, f"{folder}/t_{'ring' if picture == 'ringgold' else picture}"     # a plain golden ring keeps the picture of the game
                        if not ring:
                            break
    return out


def inside(folder, tabs=",".join(TABS)):
    from komp_icon_shot import SHOWN
    from komp_session import say
    from komp_trials import NEXT_TAB
    from run import POPUP, Run
    run = Run(Path(folder))
    turned, wanted = 0, tabs.split(",")
    for tab, rows in things().items():
        turned += TABS[tab][0]                  # the page opens on the tab of the last visit, the first time on the weapons
        if tab not in wanted:
            continue

        def look(tab=tab, rows=rows, steps=turned):
            run.con("player.removeallitems")
            time.sleep(1)
            run.con(*(f"player.additem {form} 1" for form in rows))
            time.sleep(1.5)
            for _ in range(8):                  # a thing may begin a quest, and its window holds the bag shut
                if run.g.ask(POPUP) == "no window":
                    break
                say("INFO", tab, "a window of a quest was closed")
                time.sleep(1.2)
            run.open("Inventory")
            for _ in range(steps):
                run.g.ask(NEXT_TAB)
                time.sleep(.6)
            time.sleep(2)
            shown = [x.rsplit("|", 1) for x in run.g.ask(SHOWN).splitlines() if "|" in x]
            run.g.still("bag_" + tab, 3840)
            run.close()
            have = {x[1].lower().split("menus/icons/")[-1].rstrip("_") for x in shown}      # a ring of ours has its name filled up with _
            lacking = [f"{name}: {icon}" for name, icon in rows.values() if icon not in have]
            run.check(f"the pictures of {tab}", bool(shown) and not lacking, f"{len(rows)} things, {len(shown)} rows", *(["lacking", lacking, "shown", sorted(have)] if lacking else []))
        run.case(tab, look)
        turned = 0
    say("RESULT", "bag", "FAILED: " + "; ".join(run.bad) if run.bad else "nothing failed")
    return 1 if run.bad else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["list"]:
        for tab_, rows_ in things().items():
            print(tab_, len(rows_))
            for form_, row_ in rows_.items():
                print("   ", form_, *row_)
    elif sys.argv[1:2] == ["inside"] and len(sys.argv) in (3, 4):
        sys.exit(inside(*sys.argv[2:]))
    else:
        raise SystemExit(__doc__)
