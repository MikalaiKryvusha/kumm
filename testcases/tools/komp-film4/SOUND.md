# Sound of film 4

> **Created:** 2026-12-27 12:22 +03:00 · **rewritten:** 2026-12-27 14:58 +03:00 +03:00, the recording on the screen of the owner is not needed any more · **Parent:** [README.md](README.md) · **Status:** laid by `mix.py`, 119 sounds, heard by nobody yet. [NOT-TESTED]

**The sounds come out of the archives of the installed game,** `Oblivion - Sounds.bsa` and `DLCShiveringIsles - Sounds.bsa` in `Content/Dev/ObvData/Data`. They are single files: torch, fire, frost and lightning with cast, flight and impact, steps on every ground, wind of mountains and forests, the crowd of the Arena, thunder, birds, water. So nothing is recorded, no game is started, and no voice or menu can get into the track. `.work/film4/kit/bsa.py list <word|word>` shows the names.

The first plan was one visible start and `komp-audio/game_sound.cpp`, because the game is almost silent on the hidden desktop. It stays possible for a sound the archives do not have.

| Command | What it is for |
|---|---|
| `mix.py theme` · `mix.py live` | the track to the length of the film, `F:/ai_sandbox/KUMM_TEMP/film4/sound/mix_<music>.wav`, `master.py` finds it by itself |
| `mix.py flashes` | the moments at which the picture of a take jumps to bright. A blast has to be heard there. Run it after every new accepted take of a spell and correct the seconds in `SOUNDS` |
| `mix.py levels theme` | music and sounds bar by bar. The music leads. The sounds come forward in bars 12 to 15, 24, 28 and 29 to 31, everywhere else they stay 5 to 12 dB below it |

**What each chapter sounds like.** Rain and the torch · wind over the roofs and one deep breath of fire when the capital wakes · the same four steps on stone and then on snow, the cut lies on a step · drops and steps with an echo, the ball that flies away, half a bar of black with nothing but the echo of the blast · a slow deep heart, grass under three pairs of feet · the torch and each lantern that wakes · waves, wind that grows · thunder on the first beat of the third act, the crowd, the spells · three bodies, the roar of the tiers · birds, water, and the torch that goes out.
