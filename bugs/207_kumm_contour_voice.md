# Bug 207 · Stale environment triggered a Windows voice in the interview

**Status:** Local fix, silent render verified. S2 · 2026-12-20 15:17 +03:00. [OWNER] «ЧТО БЛЯТЬ С ГОЛОСОМ?????????????»

The interview requested a retired inherited KAIF_VOICE_TOOL in ai_sandbox/tools. The user's Windows environment already named the active bridge in _devtools. The failed child launched SAPI and wrote call-voice.wav at 15:16:47. The established engine and voice rules remain at D:/work/_devtools/silero_tts/VOICE_RULES.md.

The project review command now takes its file command from the local marker and has no system voice fallback. Direct voice-soft and the Kimi permission path use the configured command ahead of stale environment overrides. [Regression](../tools/test-contour-voice.mjs) forces invalid environment paths, renders the actual interview call without playback and verifies the missing tool and quiet branches. The user's Windows configuration was left untouched.
