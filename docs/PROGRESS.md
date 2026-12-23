# Progress

Claude: edit in place and keep this under 80 lines. Replace old notes, don't append a log.

## Now

- Milestone: M1 (Deformation as text)
- Step 6 passed 2026-12-23: f lives in Shaders/Test.ush (SinXtoZ, #pragma once), called from M_WPOTest's Custom node; engine's own /Project mapping (no StartupModule; Source/ back to HEAD). Reload loop: edit .ush, touch node, Apply. Bad-path test done. New wave (500, 1000) chosen deliberately. Not yet committed.
- Next step: M1 step 7 — g(x,y,t): boxes on the dense plane ride the surface without shearing. Start by asking learner's design (how a box's vertices should move so it doesn't shear). Song ignored in Content/Audio.
- Open problems: Cesium has no UE 5.9 build yet (checked 2026-12-18). See M7. Plan: CesiumGeoreference origin at city centre (not tiles as plain actors). Origin param dropped for now (revisit for f pivots or M10). Idea for M10: one tileset per block from the M6 converter, each Cesium3DTileset actor moved (unverified).
- Deadline: none; own pace. Most done by 2027-01-11 would be nice. Cuts if needed: syllabus order (M11, M10, AI pass).
- Last session: 2026-12-19. Kept Blueprint-template project (add C++ when M1 needs a module). Kept long path; fallback is building Cesium outside the project. VS Community 2026 (18.13) installed.

## Skills

0 new · 1 seen it · 2 did it with hints · 3 did it alone · 4 can explain and debug it

| Skill | Level | Evidence and gaps |
|---|---|---|
| Editor basics (levels, Details, Content Browser) | 1 | Finished UE5 Starter Course 2026; not tested yet |
| Git LFS | 2 | Wrote .gitattributes with !-exception, verified with check-attr and fresh clone. Gap: anchored / patterns in .gitignore (2026-12-23 recall had it backwards; check-ignore task set), backslashes |
| Materials (graph, instances, unlit) | 2 | Self-reported: parameters, instances, roughness maps in starter course; untested here |
| HLSL, Custom node, `.ush` files | 2 | Wrote Custom node (pos,time -> float3 offset) for sine WPO; moved it to a .ush function with #pragma once (hints). Gap: .ush reload loop, LWC / world pos inputs |
| World Position Offset, coordinate spaces, units | 2 | Built sin(X/500) WPO graph; knows WPO = f(p)-p and vertex sampling. Gap: Sine node Period, coordinate spaces |
| Material Parameter Collections | 0 | |
| Post-process materials, scene depth | 0 | |
| Sequencer: tracks, keys, audio, camera | 0 | |
| Sequencer: easing, blending, custom tracks | 0 | |
| Blueprints | 2 | Tutorial pole+ragdoll; built BP_DensePlane (reparent, override event, instance-editable vars) with a worked example. Gap: recalled vars only with help |
| Unreal Python | 0 | |
| Splines | 0 | |
| glTF, 3D Tiles, KTX2 | 0 | |
| Cesium for Unreal | 0 | |
| Profiling (frame time, VRAM) | 0 | |
| Movie Render Graph / Queue | 0 | |
| C++ language | 0 | Strong in other languages |
| Unreal C++ (UObject, modules, builds) | 1 | Added module, built in VS; wrote StartupModule + Build.cs dep + LoadingPhase with hints. Gaps: macro wiring, includes |
| Sequencer C++ (sections, channels, track editor) | 0 | |

## Features

todo · wip · works (passes its check) · done (committed, and I can explain it)

| # | Feature | Milestone | Status |
|---|---|---|---|
| 1 | Git + LFS on GitHub | M0 | done |
| 2 | Deformation f(x,y,z,t) written as text | M1 | wip |
| 3 | Surface height g(x,y,t) that carries buildings with it | M1 | todo |
| 4 | Live viewport update while scrubbing | M2 | todo |
| 5 | Music on the timeline | M2 | todo |
| 6 | Constant-velocity camera | M2 | todo |
| 7 | Crossfades: variable length, selectable shape | M3 | todo |
| 8 | Clips: drag, stretch, reorder, parameters, preset library | M4 | todo |
| 9 | Stacked animation layers | M4 | todo |
| 10 | Scalar clip layers for s(t) and fog distance | M4 | todo |
| 11 | Beat markers from the music | M4 | todo |
| 12 | Sky matching the baked light (overcast, sunny) | M5 | todo |
| 13 | Fog that fades terrain into the sky, 2–10 km, culls beyond | M5 | todo |
| 14 | Compressed Helsinki tiles, small enough for the SSD | M6 | todo |
| 15 | Streamed tiles with automatic LOD, culling, memory budget | M7 | todo |
| 16 | Deformation working on real tiles | M7 | todo |
| 17 | Draft render of the whole song | M8 | todo |
| 18 | Draw a road, straighten it with s(t) | M9 | todo |
| 19 | Melbourne tiles with generated LODs | M10 | todo |
| 20 | City blocks rearranged into one continuous shot | M10 | todo |
| 21 | Draggable markers t₀, t₁, … inside clips | M11 | todo |
| 22 | Final square render, safe to rotate | M12 | todo |
| 23 | AI detail pass | M12 | todo |
