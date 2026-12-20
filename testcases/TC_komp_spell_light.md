# TC — the light of spell discharges (hotfix 0.4.1, the stand for Nikolai's comparison)

**Basis:** Nikolai 2026-12-19 20:17 «от заклинаний света мало, словно их не затронуло увеличение другое» (OblivionRemastered plan 139); 2026-12-20 01:45 «мне нравится твое предложение, и я хочу это потестировать. Дашь моему герою много разных заклинаний … с дешевой ценой произношения, разные школы, разные эффекты свечения, и я прямо там в переще субъективно оценю»; 01:46 «сделаешь твою предложенную яяркость, и тогда дашь мне тестировать. Голосом позовешь». The proposal he liked (plan 139, 01:4x): the light in the hand 500–1000 lm / 10 m, the projectile like a tall torch 2500 lm / 8–10 m, the flash at the hit 5000–10 000 lm / 10–12 m fading in 0.3–0.5 s, school colours kept, no new shadows.
**Stand:** the owner's Full RU, his last save (the cave with the campfire), `kcscmd "ObvConsole psb"` (every spell) and `kcscmd "ObvConsole tgm"` (no magicka cost); probe `kcsspell` (`testcases/tools/komp-editor/probes/probes51.lua`) assembled into the remote; the game started by `testcases/tools/komp-editor/start.ps1` with a fresh save backup under the machine lock.
**Dimensions:** the three lights (hand, projectile, hit) × modes (stock, proposed, low, high, set); schools (Destruction fire, frost, shock; Restoration; Illusion; Alteration; Conjuration; Mysticism); the switch takes effect on the NEXT spell and leaves a spell in flight as it was; the log keeps the game's own values per class. Not covered: controller, English, the cost (one callback per spawned effect, no frame work), the pak edit itself (a later step after Nikolai's choice).

| # | Case | Steps | Expected | Status |
|---|---|---|---|---|
| S1 smoke | The game's own values are read | `kcsspell stock`, cast a fire projectile at a wall, `kcsspell` | lines «hand …», «proj …», «hit …» with `I=` (the game's own maximum), fades, radius; nothing set | |
| S2 smoke | Proposed light is set | `kcsspell proposed`, the same cast, `kcsspell`; `kcslight arm` before the cast | the lines say «set 750 lm…», «set 2500 lm…», «set 7500 lm…»; the projectile light's intensity read 1 s after the cast is ≈ 124 000 unitless, radius 900 | |
| S3 | Seen in the game | the same view in the cave, stock then proposed, a frame of the projectile in flight and of the hit | the cave walls around the projectile and the hit are visibly lit in proposed, barely in stock; colours the same | |
| S4 | Switch back | `kcsspell stock`, cast again | the lines read «stock», the light as in S1 | |
| S5 neighbour | Other schools | frost, shock, a Restoration and an Illusion spell in proposed | every effect with a light gets the set values; effects without a light log «no light» or `use=false`; no Lua error in UE4SS.log | |
| S6 neighbour | The stand for Nikolai | `psb`, `tgm` in his save | his spell menu lists spells of every school, casting costs no magicka | |

## Run 51 (2026-12-20 02:02–02:10, the owner's Full RU, his last save in the cave, `start.ps1 -Backup backup52`, the cast key Q)

- Hygiene: `luac -p` on the probe and the assembled remote; the start script's new 20 s launcher wait found the launcher and pressed «Играть» (the 01:46 failure).
- S6: `kcscmd "ObvConsole psb"`, `kcscmd "ObvConsole tgm"` at 02:03 returned «ran», and I did not check the result. At 02:15 Nikolai asked whether he had the spells; I sent the plain forms `kcscmd "psb"` and `kcscmd "tgm"` (the remote's own TES commands, «coc», «player.additem», go without a prefix). 02:16 Nikolai «уже дал, вижу»; frame `spell51/after_psb2.jpg`: the Magic tab lists spells, among them psb's unnamed «<Неизвестно>» entries — **pass**. Which of the two forms worked is not separated.
- S1 smoke: `kcsspell stock` + Q → hand `use=false I=5000`, projectile `use=true I=3000 in=0.50 out=0.50 radius=600`, hit `use=false I=5000` — **pass**; the game's fire spell lights only the projectile.
- S2 smoke, first version: `kcsspell proposed` + Q → values set (37 302 / 124 340 / 373 019 unitless), `kcslight` saw the hand and the hit lights alive — but **fail** by Nikolai's eye (02:06–02:07): the hand and the hit lights white and glowing for seconds. Cause: switched-on lights keep their default white `Light Color` and `Light Lifetime` 0 (= the whole particle effect's lifetime). Fixed: colour from the same spell's projectile, hand 0.35 s + 0.2 s fade, hit 0.1 s + 0.4 s fade. Second version: all three `comp=255,160,89`, `life=0.35` / `0.10` — **pass**.
- S3, frames `.work/komp-editor/spell51/s3b_sheet.jpg` (10 frames, 0.35–2.39 s after Q): the hand glows orange, the far wall lit warm at the hit, nothing left glowing at the hit point 0.6 s later — **pass by my eye**; the comparison with stock is Nikolai's (taste).
- 02:09–02:12, Nikolai's remarks while casting, each applied by a live probe reload (plan 139): hand 750 → 250 lm; projectile 2500 → 4000 lm / 10 m, fade-in 0.5 → 0.05 s, then 0.25 s («разгорался по мере полета»); fire spells in the world's fire colour 255 / 144 / 105 (torches 254–255 / 144–145 / 104–107 by `kcsnear`). Check of the 0.05 s version: `kcslight` two frames after the projectile's birth 88 861–99 762 of 198 944 unitless (777 of 124 340 with the game's 0.5 s) — **pass**.
- S5 shock (02:16–02:22, Nikolai casting): first the projectile gave no light (its light ships off with a black colour) — **fail**, fixed (form main colour), cast 02:17:26 blue 123 / 173 / 255 — **pass**; hit flash «не становится ярче» — the frame trace showed 4 % of the set value for two frames (lifetime 0.05 < fade-in 0.1) — **fail**, fixed (fade-in 0.02, lifetime 0.22, fade-out 0.15), trace 02:22:53 peak 746 039 of 746 039 — **pass**.
- S6 again (02:29–02:33, Nikolai «дай магии, но не все подряд, по одному из каждого эффекта» after reloading his save): `spell_sampler.py --send` picks one `Standard*` spell per light effect (33 of 36; no standard spell for Resist, Reanimate, Clairvoyance). By EditorID `player.addspell` ran and added nothing (Nikolai 02:31 «не появились»); by FormID read from Oblivion.esm the game announced each spell («Легкое ранение добавлено в список заклинаний игрока», frame `spell51/sampler2.jpg`) — **pass**. The TES console here takes FormIDs, not EditorIDs. `tgm` is a toggle: sent at 02:15 and again at 02:30, its state is not read.
- Frost (02:28 «лед, слишком долго на стене светится»): a frost spell with an area takes the fog branch (`IsFogProjectile`), whose light holds until the fog ends; the probe now clears the flag after OnStartPlay so the light takes the flash path — not yet observed.
- S3 / S5 by the owner's eye, 02:38 Nikolai «боевые дистанционные проверил, все очень красивые»: projectiles cast per the log — fire 129, shock 153, frost 6, Damage 3, Drain 1, Weakness 5, Burden 4, Charm 8, Frenzy 2, Dispel 4, Restore 5, OpenLock 3, Telekinesis 2, TurnUndead 2, Illusion 8; the frost fog light took the flash path (59 «fog light -> flash» lines) — **pass** (taste verdict recorded in plan 139). Not yet looked at: self and touch spells, shields, summons.
- S4 — not run yet.
- Found: the first proposal's white, long-lived hand and hit lights (fixed in the probe; the same values go into the pak edit).

## KrinikOblivionMagicLight (the shipped mod, from 2026-12-20 13:18)

Basis: plan 139 entries 13:16–13:18 (the mod is ours, the numbers are the probe's accepted ones; Nikolai checks the light by eye, the agent checks the install and the logs).

| # | Case | Steps | Expected | Status |
|---|---|---|---|---|
| M1 smoke | The pak is built and reads back | `python -I -X utf8 tools/pack050/spell_light_pak.py` (OblivionRemastered) | «read back equal», three files `KrinikOblivionMagicLight_P.{pak,utoc,ucas}` | **pass** 13:22: 47 assets, 167 values read back equal (float32 tolerance; the 13:20 run failed only on precision 124339.7993 vs .7969), pak 347 B + ucas 150 864 B + utoc 6 483 B |
| M2 smoke | The mod loads | pak into `~mods`, Lua into `ue4ss/Mods/KrinikOblivionMagicLight`, the remote without the probe; `start.ps1` | UE4SS.log: «[KrinikOblivionMagicLight] version 1.0.0 loaded…», no Lua error of the mod, the game reaches the main menu | **pass** 13:23:48 load line, no error of the mod, «Main-menu … ready» 13:23:50 (`start.ps1 -Backup backup66`) |
| M3 | The light by eye | Nikolai loads his cave save and casts | his verdict | |
| M4 neighbour | The cost line | after his casts | «cost: N effects, … worst … ms» once a minute while effects come | |

## Run 53 (2026-12-20 13:08–13:11, the owner's Full RU without MoreQuickKeys, his cave save, `start.ps1 -Backup backup65`)

- Hygiene: `assemble.py` built the remote from 14 probe files, `luac -p` exit 0.
- Functional run: `kcsspell proposed` at 13:08 (Nikolai «наш свет»); his shock casts logged with the approved values (hand 750 lm, projectile 2500 lm, hit 10 000 lm / 20 m, curve peak 497 359 of 497 359 unitless, 0 at 134 ms) — **pass**.
- Brighter projectiles (Nikolai 13:11–13:12, accepted «давай то, что предлагаешь»): his shock casts at 13:12:25 and 13:12:32 read `set 5000 lm = 248680 unitless, radius 1200` and the hit peak 497 359 of 497 359 — **pass**. Fire 4000 lm, frost 3500 lm and the honest hit flash of the other schools (7500 lm, fade-in 5 ms, life 0.45 s) are installed and wait for his casts of those schools (he holds the game; the agent does not cast while he plays).
- Shock colour (Nikolai 13:09 «синий сместить чуть больше в белый»): `SHOCK_LIGHT` 0.60 / 0.71 / 1.00 in the probe; his casts at 13:10:00–13:10:01 read `colour<-shock`, `ovr=3`, light component `comp=203,219,255` on the hand, the projectile and the hit (was 123,173,255 / 145,184,255) — **pass by the log**; whether it is white enough is his eye. 13:12 Nikolai «не, верни нашей молнии синеву»: the override removed; his casts at 13:13:20–13:13:21 read `ovr=0`, `comp=145,184,255` (hand) and `123,173,255` (projectile, hit) — the form's blue again — **pass**.

## Decisions made without the owner

- `[AI]` The probe sets the light on each new effect actor (its blueprint variables) instead of editing the class defaults in memory: the same data, and the game's own values stay readable for the pak edit.
- `[AI]` Middle values of each range for «proposed» (750 / 2500 / 7500 lm), plus «low» and «high» at the range ends, so Nikolai can also judge the ends without a rebuild.
