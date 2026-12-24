# Launcher 0.5.0 · second review and primary verification

[Independent verdict on e14bdcc](2026-12-21_launcher050_judge2.md) · [Requirements](../../../OblivionRemastered/plans/154_DONE_EPIC_launcher_compatibility.md) · [Technical sources](../../../OblivionRemastered/researches/154_launcher_compatibility.md).

[OWNER] 21 December 2026 13:34 Minsk · «Еще раунд судью на весь лаунчер. С критикой, словно он ненавидит твой код.»
[OWNER] 13:52 Minsk · «Помнить твой список "что ты забыл сделать в лаунчере"? Как ты сейчас это оцениваешь?»

## Scope and artifact

A fresh reviewer inspected all 14 active launcher modules by entry point, adjacent scripts and the previous evidence. Verdict REFUTED, four P1 and six P2 sections. The primary agent performed the following local corrections and retests. No independent verdict on 48fff93. Existing source worktree .work/komp042/github, branch 0.4.2. No publication or changes to the installed game or shortcut.

Executable SHA-256 D49772354D435ADD56BBE31C498F44BB35F111466F4814359D5F394EDAFBF6B4. The binary check confirmed 0.5.0 with the 0.4.1 guide and 0.4.0 reporter. Local Defender custom scan returned 0, no threats reported. No public delivery or external scan.

## The six items from 20 December

Source: the KUMM conversation on 20 December beginning at 18:42 Minsk, the answer to «какие забыл взять? тоже списком» before plan 154.

| Original gap | Status on the local candidate |
|---|---|
| Can this launcher execute the whole pack recipe? | Partial. Known manifest formats, cumulative origin and edit types are checked. There is no complete pre-offer declaration of mandatory launcher capabilities. |
| Protect shipped legacy readers | Partial. Both extracted tagged parsers ignore the new series marker. A stray legacy marker defeats the isolation. Old standalone releases and manually copied bundles remain separate. |
| Sequence two updates and preserve Play on refusal | Substantial local evidence. Offer only the launcher, recheck metadata on click, suppress invalid offers, retain Play, retry with F5. No public rollout claim. |
| Detect omitted operations even at the current version | Open. With history removed from an intact Full 0.4.1 receipt, the same recipe reports installed, required=1 and recorded=0 in RU and EN. |
| Repair without overwriting preferences | Partial. Missing pack-only files recover, an explicit Quickbar value survives a later migration and retry. The current-version history gap above remains. |
| Both click orders with real old and new binaries | Open. Extracted parsers and isolated self-update hosts do not exercise both historical programs end to end. |

## Second-round findings and observations

- Stale installs. The original implementation accepted a prepared 0.5.1 choice after a 0.5.3 install. The new stand verifies refusal and the unchanged newer receipt. A truncated receipt with an available pinned recipe now blocks migration. A missing source recipe cannot establish ownership of an omitted file.
- Activation. The old code moved the shortcut target away before promoting the download. I tested File.Replace with a running disposable executable. It worked for promotion. I reproduced an IOException when using the running backup as the source for rollback. MoveFileEx with replacement now restores it in one operation after premature child exit. Missing digest match, early close, wrong version under both names and correct launch under both names passed. I did not simulate power loss during a filesystem call or every fallback state.
- Discovery. The previous decision let a pack through without launcher evidence. Missing tag, missing state, an unrelated URL and incorrect base identity are now refusal cases. The cumulative metadata reader checks content and origins before offering the pack, with no payload request. A private window used four loopback metadata requests. The pack offer gave way to a newer launcher on click, withdrawal hid both actions and retry restored the launcher action. The prior receipt stayed intact. The UI test uses dry dispatch. Actual transfer calls are exercised separately.
- Metadata. The previous parser accepted true for format. Fractional, string and Boolean cases are rejected. The publisher now checks eight effective profiles, ZIP members, launch entries and game marker. Tests omit a required row, misroute a ZIP member, duplicate a voice option and change the fingerprint. The real 0.4.1 replay produced 23 assets and 61,793,943 B with the original cumulative inventory hash.
- Input. Real WinForms controls on a private desktop passed Tab, Escape, language, independent voice and edition changes, selected row visibility on reopen and scale change, ignored blank and right double clicks, and dry Play. Dry mode does not isolate installer operations. Keep disposable roots.
- Prior findings. Twenty unchanged relayouts triggered 120 column FontChanged events before correction and zero after. The Fixed 0.1.0 export check originally rejected payload/plugins-fixed-en.txt. It now accepts the five checked-in files using the historical path convention. Full legacy archive publication and physical monitor movement remain untested.

## Costs and limits

A temporary instrumented compilation recorded completed Komp.Hash calls on managed game paths, excluding Shipping and the initial installation. The same driver adds a final independent inspection. These counts describe logical input to hashing, not physical disk traffic, total program I/O or latency.

| Warm path | e14bdcc calls and bytes | 48fff93 source calls and bytes | Final transport |
|---|---|---|---|
| Full RU | 2,302 · 35,700,132,000 | 1,434 · 21,428,933,493 | 645 selected hashes, resume at 2,254,592 B, 5,872,279 B served |
| Fixed RU | 150 · 28,676,371,595 | 90 · 17,205,822,957 | 61 selected hashes, 663,979 B served |

The locked installer now makes one plan for a directly requested profile and reuses the result of a full inspection. Explicit plans retain the key comparison. Full verification remains proportional to installed size. Initial counter parsing failed because a compiler-generated name contained a pipe. I corrected the parser and repeated both comparisons.

## Reproduction

From KUMM use TEMP, TMP and TMPDIR under .work/tmp and KOMP_TEST_TREE=komp042. [Previous commands](2026-12-21_komp042_local.md#reproduction) for build, metadata, legacy parsers, delivery, self-update, settings, variants and UI. Current checks passed all eight simulated profiles, 29 settings checks, 64 transitions and both UI languages at six simulated scales. The 960-wide About trace captured 144 samples, first restored at 6 ms. Logs in .work/komp042/_work/round2_*.log, r2_komp050_review.log and read_{before,final}_*.log. The self-update failure in r2_komp040_selfupdate.log predates the MoveFileEx correction.

~~~powershell
python -B -I -X utf8 testcases/tools/komp050_review.py
powershell -NoProfile -File testcases/tools/komp050_binary.ps1
python -B -I -X utf8 testcases/tools/komp050_reads.py before fixed ru
python -B -I -X utf8 testcases/tools/komp050_reads.py final fixed ru
python -B -I -X utf8 testcases/tools/komp050_reads.py before full ru
python -B -I -X utf8 testcases/tools/komp050_reads.py final full ru
python -B -I -X utf8 .work/komp042/github/pack/make_manifest.py .work/komp042/github/pack/fixed-0.1.0 --tag v0.1.0 --version 0.1.0 --check-only
~~~

Continue with the same-version operation audit, fault injection during executable replacement, incomplete prior receipts without a cached recipe, old executable sequence testing in isolation and a real mixed-DPI setup. Secondary review observations on build resource completeness, startup disk reads and RC feedback remain unverified. Phase 5 remains deferred.
