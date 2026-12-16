# Establish the migration inputs

Goal and acceptance from [phase 1](80_EPIC_conan_320.md), “Preserve the old inventory and verify the download.” A successful comparison requires two traceable inputs.

- [x] Locate the existing game and the active download. Only inspect the clean folder.
- [x] Keep the CL-383549 inventory and a hash list of user data.
- [ ] Require matching size and all pieces of the 3.2.0 download. If incomplete, keep both folders intact and retry as data arrives.
- [ ] Record ProductVersion, check space and copy into a separate directory. Do not start the downloaded source directly.
