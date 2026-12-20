# Release trust · KOMP 0.4.0

**Created:** 2026-12-20 14:56 +03:00 · [Owner report](../../researches/oblivion/KOMP_RELEASE_TRUST_ru.md)

## 1. Work

Check whether the downloadable launcher can be linked to public sources, release hashes and an independent file report. Acceptance for this investigation requires a controlled compilation, a negative control and a comparison with the published digest.

## 2. Contour

REAL WORLD: existing Windows development host, public MikalaiKryvusha/krinik-oblivion-mod-pack tags, installed launcher, retained RC1 records and art. Isolated directory without the private pack. No GitHub publication, account changes or file uploads.

## 3. Runs

- 2026-12-20 14:46–14:49 +03:00 · `gh api repos/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tags/v0.4.0`, also launcher-v0.4.0 and actions/workflows. Compared the SHA256SUMS.txt rows by asset name, excluding two local notes. `Get-FileHash` and `Get-AuthenticodeSignature` on the release EXE. `gh attestation verify KrinikOblivionLauncher_0.4.0.exe --repo MikalaiKryvusha/krinik-oblivion-mod-pack`. VirusTotal web lookup by the already public SHA-256 only.
- 2026-12-20 14:49:59 +03:00 · `git archive --format=zip --output=code.zip launcher-v0.4.0` at 637a62c, extract under public. Run `python -B -I -X utf8 public/KrinikOblivionLauncher/make_res.py` and `python -B -I -X utf8 public/KrinikOblivionLauncher/build.py`.
- 2026-12-20 14:50:28–14:50:35 +03:00 · Add the two original art inputs in the paths named by make_res.py. Generate once, build twice. At 14:51:37–14:51:39 replace only the generated resource directory with the local release inputs and rebuild. Compare EXE and resource SHA-256 values and PNG chunks. At 14:55 compare the exported checksum list with the 97 public asset names again.

## 4. Checks

Hygiene: 97/97 public asset digests matched local records, manifest 656/656 entries with hashes, Windows NotSigned. Both immutable flags false. The API listed zero workflows. Attestation lookup HTTP 404. The public hash lookup returned Item not found.
Functional run: the release toolchain failed without the original pictures. With regenerated resources both outputs had SHA-256 4ca284985420f941d07596714bf2dcb4d81d2c6940e5d86c2a1e27136fed61eb. Using the saved resources produced e15f139a0752e5619a1e2c5b82b34024ec1677148beb276cf51d5f08ba619cdb, matching both GitHub assets and the local EXE.

## 5. Found

- The tag omits the private wallpaper and logo inputs. Generated PNG metadata differed in eight files. The archive's version of the feedback tool also embeds three pictures. A fresh public checkout needs exact resource inputs to reproduce the released bytes on this host.
- A local rebuild with the same compiler is not an independent build on a GitHub runner. No antivirus verdict was available for this hash.

## 6. Traces

[Checksum list](../../researches/oblivion/KOMP_040_SHA256SUMS.txt), [tagged source](https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/tree/launcher-v0.4.0), release 0.4.0-rc1. The check used local disposable copies only.

## 7. Verdict

Partial. Exact local match with retained inputs. Public-source-only reproduction failed. No claim about file safety or a verified build on GitHub.
