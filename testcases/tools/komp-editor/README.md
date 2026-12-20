# KOMP character editor stand

Tools for test runs of the character editor and its «Облики» tab (KrinikOblivionCharacterSaver) on the owner's Full RU install.
Moved here from `.work/import199` on 2026-12-19 (bug 199, run 30): a later chat finds them in the repository, not in a scratch folder.
Run output (backups, frames, sheets, the remote's original actions file) goes to `.work/komp-editor/`.

## One run

1. Snapshot the remote's installed actions file once per run (the restore source):
   `cp "D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/ue4ss/Mods/KompScene/Scripts/actions.lua" .work/komp-editor/actions.installed.lua`
2. Put the probes into the remote: `python -I -X utf8 testcases/tools/komp-editor/assemble.py .work/komp-editor/actions.installed.lua testcases/tools/komp-editor/probes "<game>/…/KompScene/Scripts/actions.lua"`.
   The remote re-reads its actions file on every call, so a new probe needs only a new assembly, not a restart.
3. Install the mod under test: `python -I -X utf8 testcases/tools/komp_presets_install.py` (`--restore` puts the catalogue's scripts back).
4. Start the game in the background with a fresh save backup (takes the machine lock, waits for the game to exit):
   `powershell -File testcases/tools/komp-editor/start.ps1 -Backup backupN`.
5. Reach the editor: `python -B -I -X utf8 testcases/tools/komp-editor/editor.py`, then read `UE4SS.log` once for «Character editor ready».
6. Act and read: `call.py <action> [arg]` (one remote call), `steps.ps1 -Keys E,E,Q -Name <sheet>` (physical keys, header state after each),
   `crop.ps1`, `keyvideo.ps1` (60 fps video of key presses), frames by `ConanExiles/_config/capture-window.ps1 -Process OblivionRemastered-Win64-Shipping`.
7. After the run: close the game, copy `.work/komp-editor/actions.installed.lua` back over the remote's file, compare the saves with the backup
   (only `SaveGames/saves_meta.sav` and `Config/Windows/Engine.ini` change normally — see the game map), release the lock.

## Probes (`probes/`)

| Action | What it reads or does |
|---|---|
| `kcsheader` | header index, page switcher visibility, each header button's selection flags |
| `kcsnative` | buttons and labels, the race's `HeaderLabes` count, `GetMaxTabValue`, the switcher's pages and active index |
| `kcskeys` | every loaded `InputMappingContext`: key → action |
| `kcsctl off` · `kcsctl page N` | removes the mod's `KCS_*` key contexts (the mod puts them back on the next page switch) · `SwitchPage(true, N)` |
| `kcsindex N` · `kcsback` | sets the header index · presses «Назад» |
| `kcsrestart [Mod]` | restarts a Lua mod in the running game (UE4SS `RestartMod`): install the new scripts, restart, check — no game restart; works (2026-12-20 00:21: the mod's script re-ran in 14 ms) |
| `kcsusmap` | writes `Mappings.usmap` through UE4SS `DumpUSMAP()` (move it out of the game folder afterwards) |
| `kcscmd <line>` | one console command; TES commands go without a prefix and take FormIDs, never EditorIDs (run 51: `player.addspell <EditorID>` added nothing) — `kcscmd "psb"`, `kcscmd "player.placeatme 00025314 1 300 0"` (a cave rat 3 m ahead) |
| `kcsspell <stock\|proposed\|low\|high\|set H P X>` | spell light switch for every new spell effect (run 51, `probes51.lua`); `kcsspell` alone returns the last lines; per-spell values in `SPELL_VALUES`; «hit curve» lines in UE4SS.log trace each hit light frame by frame |

Helpers outside the remote: `esm_forms.py <TYPE> <regex>` — EditorID → FormID from the game's Oblivion.esm (`esm_forms.py CREA "^CreatureRat"`); `spell_sampler.py [--send]` — one vanilla spell per light effect, added by FormID; `spell_frames.ps1` — a burst of window frames after the cast key Q.
