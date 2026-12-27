# KOMP Full · KrinikOblivionGraphics research, 21 December 2026

[Plan 166](../../../OblivionRemastered/plans/166_krinik_oblivion_graphics.md) · [findings and research sources](../../../OblivionRemastered/researches/166_graphics_ru.md) · [4K gallery](../../../OblivionRemastered/releases/0.5.0/comparison/graphics257/index.html) · [implementation](../../../OblivionRemastered/tools/pack050/graphics.py)

## Scope and versions

Local development on Steam 1.512.105.0, Full RU 0.4.1 with the 0.5.0 changes. The [original bug](../../bugs/256_komp_graphics_reapply.md) involved the eight settings which reverted after opening Graphics. The owner asked to keep lighting only. The new Full script retains the credit, original event and SkylightIntensityMultiplier, Color.Mid, EyeAdaptation.LensAttenuation and LightMaxDrawDistanceScale. EnhancedLightRadius already writes the same light draw distance. We kept both existing owners of that identical value. No new tick, reapplication loop or input hook.

The 24 removed commands, grouped by source, had the following values:

| Group | Rabbit's startup commands removed |
|---|---|
| Vegetation and distance | foliage.DensityScale 1, grass.DensityScale 2.4, foliage.LODDistanceScale 5, r.ViewDistanceScale 5 |
| Occlusion | r.AmbientOcclusionLevels 3, r.AmbientOcclusionRadiusScale 1, r.AmbientOcclusionMaxQuality 77, r.SSAO.Quality 4 |
| Reflections and shadows | r.Reflections.Denoiser 2, r.Shadow.MaxResolution 2048 |
| Lumen | r.Lumen.GlobalIllumination.Quality 5, r.Lumen.Reflections.Quality 5, r.Lumen.Scene.Lighting.AsyncCompute 1, r.Lumen.ScreenProbeGather.AsyncCompute 1 |
| Clouds | r.VolumetricCloud.SampleCountMax 128, r.VolumetricCloud.ViewRaySampleCountMax 128 |
| Geometry and memory | r.Nanite.MaxPixelsPerEdge 0.5, r.Nanite.MaxNodes 1500000, r.Nanite.Streaming.StreamingPoolSize 256, r.Nanite.Streaming.MaxPageInstallsPerFrame 64, r.Streaming.LimitPoolSizeToVRAM 1 |
| Tracing | r.RayTracing.Nanite.Mode 1, r.RayTracing.Culling.Radius 40000, r.RayTracing.Nanite.MaxBuiltPrimitivesPerFrame 43000 |

## Procedure and results

Developer scripts and raw UE5 export evidence in .work/graphics257. deploy.py tested a changed script, a missing language and a Fixed alias. Lua replay verified the four commands on two viewport events. Both Full profiles share the modified artifact, Fixed references and profiles stayed unchanged. fov.py tested replacement of the three Better FoV container files, including actual descriptor hashes and round-trip of DT_Modern_Settings_GraphicsGeneral. The two ranges appear in both the array and the serialized table. Stock VSync metadata is preserved. Neither graphics path edits game executables or personal settings files.

Desktop Play, guard with 64 files, Continue on the owner's hill quicksave, fresh load marker and 32-second stationary hold. Local records in .work/sprintfov/{light,lab,lab2,lab3,native}. PresentMon 2.6.0 with 10-second samples, game in focus, readbacks outside samples. Camera, overcast and weapon fixed within each accepted pair. The light run moved about 11 game units from the archived pose before the pair. The lab and native runs matched the original pose. Game time progressed. Excluded light/before, fresh1 and after for lost focus or an interrupted pose. No flights. All five exits 0 and all 64 files matched after each. No additional save files. The 0.5.0 development changes have not been published.

| Actual PID | Before Graphics | After Graphics | Notes |
|---|---:|---:|---|
| 9220 | 65.32 | 65.92 | light/fresh2 and clean |
| 37532 | 66.69 | 66.48 | lab/fresh and after, original table won |
| 404 | 66.69 | 66.61 | native/start and after, final local installation |

In all three pairs only r.SSR.Quality changed among 72 reads (3 to 1). The previously observed 39 to 64 FPS discontinuity was absent. Compared with the old startup, 13 of 24 removed settings returned different numbers. In addition to the prior eight, the five were r.RayTracing.Culling.Radius 40000 → 30000, foliage.LODDistanceScale 5 → 1, r.Nanite.MaxNodes 1500000 → 2097152, r.RayTracing.Nanite.Mode 1 → 0 and r.RayTracing.Nanite.MaxBuiltPrimitivesPerFrame 43000 → 8388608. Same numeric reads for the rest do not establish that each CVar exists or has a visual effect.

## Menu test

The initial test package conflicted with 000_BetterFoV_P, which included the same GraphicsQuality and GraphicsUpscaler exports as stock. The loaded table stayed at 26 rows. A temporary priority override made it 27. The extra Step row supplied five values, a Russian description and native arrows. Reading the CVar confirmed 0.2, 0.4, 0.8, 1, 1.2 and wrap in both directions. The original foliage group remained at 2 and foliage density stayed at 0.8.

PID 38200 placed the row above Foliage. Apply wrote grass.DensityScale=1 in Save_Settings.sav and the world read 1. Reopening Graphics showed 100% but applied 0.8. PID 22376 placed the same row below Foliage and loaded the preserved test settings. Both on load and on menu entry it read 1. Changing to 40%, applying and reopening retained 0.4. Native menu proof only. No fifth aggregate preset, bilingual rollout or unpaused menu implementation. Removed the test packages by exact hash after exit. Final PID 404 read 26 rows and both FOV ranges 60–140. English was verified at the artifact level only. Steam Deck and other platforms untested.

## Remaining verification

Independent review confirmed the percentages and profile ownership. The 0.5.0 release assembly still needs to call the two functions. Ran the [isolated rebuild test](../tools/komp_graphics257.py) with .work/graphics257/backup/catalog.json, the installed Krinik_Oblivion_Mod_Pack_0_4_1 folder and game root. The reconstructed catalogue matched the local one exactly, including fixed references. All four generated bodies matched installed files. PASS, 20:11 Minsk.

Repeat with other graphics profiles and hardware, in a sunlit forest, city, interior and moving view. Confirm visual quality with the owner. Validate the dedicated transparent settings menu independently from the existing paused menu. Test restoring custom choices when another preset is applied, cancel, restart and conflicting mods. Keep the actual renderer state and displayed selection synchronized.
