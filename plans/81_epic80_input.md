# Establish the migration inputs

Goal and acceptance from [phase 1](80_EPIC_conan_320.md), “Preserve the old inventory and verify the download.” A successful comparison requires two traceable inputs.

- [x] Locate the existing game and the active download. Only inspect the clean folder.
- [x] Keep the CL-383549 inventory and a hash list of user data.
- [x] Require matching size and all pieces of the 3.2.0 download. If incomplete, keep both folders intact and retry as data arrives.
- [x] Record ProductVersion, check space and copy into a separate directory. Do not start the downloaded source directly.

Verified 597 files and 3,821/3,821 pieces. CL-386452. Local working directory D:/Games/Conan Exiles 3.2.0. The source in D:/Instals and its download metadata remain intact after removal of the download client entry.
