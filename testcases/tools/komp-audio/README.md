# Sound of the game alone

`game_sound.exe <process id> <seconds> <new file.wav>` records one process and its children, 48 kHz, two channels, 16 bit. The voices of other agents and the owner's music stay out. Build with `build.cmd <output folder>`, Visual Studio is needed. It prints how many seconds carried sound, exit code 3 means that the process played nothing.

[TESTED: 2026-12-22 · testcases/reports/2026-12-22_komp_voices273_offline.md · a quiet tone played by a process and by the child of a process, both recorded at −45 dB] Not used on the game yet.

- `komp-voices/voices.py` records talks with it and names the sound file that was played: the recording is compared with every sound of the line on the screen. Proven on made-up recordings with noise and echo, 0.93 and 0.90 for the right file, 0.14 at most for the others.
- Decoder of the game's `.wem` files: vgmstream r2168, official release, `D:/work/ai_sandbox/_tools/vgmstream/app/vgmstream-cli.exe -o out.wav in.wem`. Archive sha256 692d45070852… equals the one GitHub names.
- A `.wem` comes out of the game with `repak get <pak> "OblivionRemastered/Content/WwiseAudio/Media/English(US)/<number>.wem"`.
