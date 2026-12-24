# Game exited after activating the post-victory gate in a development scene

> 🔴 **Kept as a bug of the pack.** 24 December 2026, 22:20: the remote no longer closes gates by force, but the game does it itself for older gates after a victory, and a player can walk into one. To be tried once on that way.

## 14 December, 22:24 Minsk. Safety of the developer remote

[OWNER] «давай закрывать эти дыры по вылетам, если это мы - чинить наш пульт, чтобы не вылетала игра, когда ты им пользуешься».

The original log shows `obv 000623bc.ForceCloseOblivionGate -> OK sent` at 20:05:25. The acknowledgement meant dispatch only. The KOMP benchmark now refuses a direct forced closure command in its dispatcher. [Guard installer](../testcases/tools/komp-scene/guard_bench.py) runs before the proof plugin is staged. Use `gateactivate` only after a live site, both test quests, original campaign state, current world and the actual prompt are confirmed. The dispatcher checks the pawn, visible menus, freeze, travel, loading screen and sublevel before injecting input. It prevents rapid reactivation for five seconds. This is a guard against accidental commands on the private stand. It does not intercept game scripts.

The HUD retained the previous destination in a text widget when the prompt was absent on screen. Require a captured prompt and two settled samples of the destination world before accepting a crossing. Do not retry blindly on timeout. Confirm the world, move the hero and aim again before another attempt. The original issue of safe automatic retirement of old sites remains separate.

Open. 14 December 2026 20:05:46 Minsk, gate120a. [OWNER] At 20:08 Nikolai wrote «нужно дебажить и чинить». The development stand used private Full RU 1ff688af and KrinikGateProof108.esp, with two substitute quests at index 71. The two campaign quests remained at zero. The test activated a portal after a console ForceCloseOblivionGate command left it visible and still marked active. A read of address zero followed fade-to-black. Logs preserved under .work/komp112/gate120a. No conclusion that normal gameplay has the same problem.

Hypotheses: missing portal destination after the forced closure, or a malformed test quest encountered during the transition or an autosave. The recorded RBP object has type 3B and form 71000800, matching the first substitute quest. Check this before changing any shipped gameplay. Acceptance requires a positive passage through a newly opened gate, with a working return and both campaign stages untouched, and verified cleanup.

## Knowledge base and evidence

[Quest Stages Tab, Construction Set](https://cs.uesp.net/wiki/Quest_Stages_Tab) describes how SetStage applies a stage item and writes journal text. [Quest Data Tab](https://cs.uesp.net/wiki/Quest_Data_Tab) documents names, icons and repeated stages. [CommonLibOB64 TESQuest](https://github.com/libxse/commonlibob64/blob/main/include/RE/T/TESQuest.h) provides the class layout, including the stage at B8. A public explanation for this exact crash was not found. The local master and the recorded failure are the primary evidence.

In the crash report at 20:05:46, OblivionThread hit a null read. RBP points to a form with type 3B and ID 71000800. Its first table matches the exact TESQuest ID 1041631 in the build's address library. The first stand quest is therefore present in crash context. A register alone does not establish cause. Its previous version had no FULL or ICON and a nonempty CNAM entry. It produced a blank blocking QuestSkillPopup on both stage changes. The stock SE11FIN quest 0005E2B7 has EDID, FULL, ICON, DATA, INDX only. Charactergen and MS17 have journal entries without titles, so a missing title alone is not proof.

Correct the stand by modeling a silent stage on SE11FIN and retaining the two substitutions, with no change to gate script bytecode. Require no popup, both real stages zero, a successful save, and successful entry through a naturally active gate without a force-close command. Use a fresh game under -NoPin. The earlier helper mistakenly treated an external game exit as a successful wrapper exit. Require an explicit success result and normal game liveness before cleanup.

## 20:19 Minsk, corrective test gate120b

The new temporary fixture uses the field shape of SE11FIN, not its values. Both proof quests now have display names and a valid icon, no start-game-enabled flag, stage 100 and no journal item. The old and new fixtures have identical SCPT records. In the new session the engine applied both stages without showing the blocking modal. Stock time advanced at ×10. The controller set 90, then 30/10/reopen. The engine made a fresh quicksave with both stand quests at 100. At 000608D5 near Fort Cedrian the portal opened naturally with one active site. The normal interaction loaded L_OblivionRD002. The player walked to the gate and selected the prompt for Nibenay Basin. The return loaded Tamriel within 383 game units of the original position. A second quicksave was completed. Both real quests stayed at zero.

**Attribution remains open.** The corrected test passed ordinary entry and return. Pinning, quest data, the chosen site and the preceding forced closure differed. The initial crash was in OblivionThread, with a test quest in context. This is not sufficient to blame the engine, a shipped plugin or the remote. Do not mark the forced closure case fixed. The game script does call ForceCloseOblivionGate for an older site after victory. Its kLife guard distinguishes that path from a new site. Confirm safe deactivation in a positive legacy-site test before release. Never activate a site still offering entry after a close request without proof that the transition is valid.

## Separate failure after the successful return

At 20:20:26, about three minutes after two normal passages and the post-return save, another exception stopped this session. This was an abort on a different worker, not a second copy of the transition crash. See [171](171_DONE_komp_manager_worker.md). The portal evidence is limited to the two completed transitions and saves. The complete session ended abnormally. Restore-Saves left two rolling files and two fresh autosaves, created outside the runner's recent activity window. The two autosaves matched the new hero ID and OnSaveComplete times. I preserved those two files locally and restored quicksave, metadata and Engine.ini only after verifying the corresponding hashes. All 58 originals and 647 installed files matched, and the temporary plugin was removed.

The old engine command [ForceCloseOblivionGate](https://cs.uesp.net/wiki/ForceCloseOblivionGate) is intended to close the calling gate immediately. I did not see that result after a console call. Do not equate the console acknowledgement to a completed closure. The controller used native settings only in gate120b. In gate120a removing the hour and timescale values still invoked benchmark defaults. Explicit -NoPin was necessary.
