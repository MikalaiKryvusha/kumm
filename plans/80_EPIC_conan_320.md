# Move the Conan pack to 3.2.0

**Goal** Leave one working Conan installation on 3.2.0 with the owner's saves, plus the pristine download and build sources per house rule 25. [Request and evidence](../researches/80_conan_320.md).

1. Preserve the old inventory and verify the download. [Steps](81_epic80_input.md)
2. Compare overridden assets and underlying game CL. Check mod loaders, launcher's offline and online matching, conflicts and settings. Reject a mixed build or incompatible candidate.
3. Deploy on a separate copy. Verify every intended mod, menu version, load, movement, feats, level-up, schedules, exit and reload. Record frame timing and errors. Keep the working 3.1.1 until this passes.
4. Switch the working target. Verify save migration and personal files before retiring only the superseded working installation. Keep one public release per intended game CL available to existing users. No release without matching feed and files.
