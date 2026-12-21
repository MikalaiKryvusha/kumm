# Launcher 0.5.0 · pre-release checks

[OWNER] 21 December 2026 16:03 Minsk. Run the four remaining pre-release checks. No publication.
1. Verify the published 0.4.1 digest and scanner status before testing. Exercise old to current, cancel, failure, retry, restart and unchanged receipt, settings and preferences. Record the exact test boundary.
2. Compare 48fff93 and candidate with identical fixtures. Cold, warm, changed file, latency, layout, input and UI at six scales in RU/EN. Verify the product remains usable when the feed or an update fails.
3. Review the whole candidate independently against the published launcher, including release tooling. Verify and correct findings. Recheck changed areas.
4. Rebuild, freeze bytes and run local Defender. The owner moved the VirusTotal release check to the publication workflow at 16:05 Minsk. Report inconsistent or missing results. Do not publish.
