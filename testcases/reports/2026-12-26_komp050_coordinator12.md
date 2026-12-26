# Full 0.5.0 · Sprint, Bruma and the thirteen choices

[Collection handover](2026-12-26_komp050_collection.md) · [Inventory plan](../../plans/komp050_icons.md) · [Engine evidence](../../../OblivionRemastered/researches/132_instances.md#sprint-and-camera-evidence)

## Gallery and t24

26 December, Minsk. Compare GET /collection/decisions with source snapshots, including the review/1015/ alias. Expected 13 affirmative deltas, no rejected replacements. Require distinct routes, the original 523, no routing of 0104C1 to the new cup, and no change of shared references without verified materials. The live snapshot in .work/coord12/votes.json matched on each side of the build and at private promotion. All 1,038 cards answered, 1,033 yes, 5 no, six comments. 1015 selected А revision 18. 523 retained Д. No writer change.

- Audit 11 independently verified source identities and produced .work/audit11/thirteen.csv. Used 24 record destinations for 13 new pictures, keeping VarlaStone and TGITreasure08 on the prior image pending material confirmation. Only ND05MiscStone matched the reviewed model without an additional material.
- .work/coord12/build24.py build against t18 and the 415-route input baseline. Two identical compositions, catalogue 28537dfa20c5, Fixed unchanged. check24.py verified 439 changed references in each of four final Full orders, both English and Russian, both voice tracks. No additional field changes. textures.py unpacked all 29 additions with the game's global container and compared every cooked texture with the intended encoded mip levels. The cup uses t_ki1947f967d1594d49_.uasset. Its 512 source cooks into a 256 shell. This check alone does not establish visible quality.
- promote.py preserved original inputs in .work/coord12/backup22 and added the verified artwork and routes to .work/ft_047/tools/pack050. No public checkout change. The installed marker remains independent of the private build.

## Game control

Full RU SynthVoiceRu 935e9cd235f6 on 1.512.105.0. Machine lock kumm-coordinator12, hidden desktop, overlay save, no foreground use. After the load at 19:34:38 held to 19:35:12. Lumen hardware tracing and reflections enabled. Previous show11a and first show12a position were below ground. Rejected the direct movement flag alone. Short trials p7/p8 confirmed both input and movement flags, speed increase and release in both directions. A stairway and a wall occluded the next two takes. Reject them even with 104 positive samples. The next two field trials had no sprint.

In show12a the field at -65805 20130 was clear. p10 checked forward motion and input before calling StartSprint on ground when the movement component did not follow. filmE.py uses the same conditional method for the comparison, repositions before each clip, checks movement mode, intent, distance, actual yaw, running flag and skeleton. This is an animation comparison. It cannot certify ordinary keyboard activation or frame time. At 19:54 all eight e_before clips passed with 102 encoded frames per clip at a fixed 60 Hz and 104 positive samples each. Side yaw −90, rear 0. Control speeds 746, 665, 661, 685. Checked the contact sheet across four times per clip.

BrumaWorld entered from Tamriel. Held 49 seconds after travel and 32 seconds after weather setup. Captured 12 and 22 at fixed FOV 78. The original street views 8 and 9 intersected a roof. street.py repeated both directions from the street and added views of the guild and garden. Check camera coordinates against the variant before showing any pair.

## Sprint preview

The owner reviewed the sprint and Bruma separately and liked both at 20:25. See the [integration decision](../../../OblivionRemastered/plans/186_EPIC_komp050_release.md#goal).

The control closed with exit 0, 64 restored files and 854 matching digests. The six-file sprint12 trial came from the SHA-checked 384 archive. On the same overlay save, at 20:01:38 show12b loaded and held 32 s. Repeated the field entry and weather hold. The short probe saw 542 before input and 661 during sprint, then released. In each of eight clips all 104 samples reported sprint. The six applicable takes loaded Mike_HumanoidSkeleton. Both staff takes kept SKEL_HumanoidSkeleton. Speeds matched the control in every pair. Checked the contact sheet across four times per clip.

On the private HTTPS 50985 sprint page, mobile Chrome at 390 px played all eight H.264 comparisons, 1728 × 720, 1.7 seconds each. compare.py requires the expected skeleton, sprint proof and 102 source frames at 60 Hz. Both sides use the same crop and scale. The playback check selected each item and view, tested quarter speed and saw no page or resource errors. The eight pairs use 16 actual game captures. No approval inferred.

20:10 Minsk. Exit 0, verified 64. Moved all six original preview files back to .work/coord12/sprint12/new. All 854 installation digests matched twice before starting the independent city trial. The trial uses ClutteredBruma.esp 313454a6cf7078 and a temporary Plugins.txt, generated by bruma.apply against t22. The four Bruma tests passed on t18 and t22.

## Bruma and the installed t24

The private /bruma.html selector passed a Chrome mobile check for all 40 images at 1920 × 1080 across ten positions, two times and both variants. Each actual position, rotation and FOV matched the corresponding camera receipt from show12a at recorded precision. The replacement angles 11 and 12 clear the original roof. No publication. The 41.8 s moving camera trial in show12c ended too close to the chapel wall. Retain the stills. B9 walking, navigation and foreground cost remain open. No ordinary first-person play claim.

At 20:23 the hidden window exited with code 0, 64 profile files verified. Returned the temporary plugin and restored Plugins.txt from the journal, verified all 854 original digests. Both game previews have been removed from the installation and retained under .work. A second check compared the live votes, then the 0.5.4 launcher transaction changed only the RU ItemArt plugin, .utoc and .ucas with backups under .work/coord12/before24. At 20:28 recipe 28537dfa20c5 was installed in Full RU SynthVoiceRu, 854 hashes verified. Audit 11 separately read all packaged routes and textures from both language and voice orders. See .work/audit11/t24.md.

