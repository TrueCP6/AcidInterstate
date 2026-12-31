# Progress

Claude: edit in place and keep this under 80 lines. Replace old notes, don't append a log.

## Now

- 2026-12-31: Presets = child section classes with own defaults; learner wants each clip to own a full copy. Unedited clip values follow later class-default changes (UObject delta saving); learner verified it in S_Main and accepts it. 4 floats per type is fine for now. Standing permission: Claude adds new deformation clip types on request (recipe in CLAUDE.md).
- 2026-12-30/31 (from git log, not discussed yet): camera pos passed to Deformer; new clip type BP_Corkscrew (Deformations/); renames MPC_Test -> MPC_Deformations, BP_SeqTrackInstance -> BP_DeformationInstance (older notes use old names).
- Milestone: M4 (clip track), in progress since 2026-12-27. M3 done + committed (763b7ee); M3 explain-back gaps: cost of large k (peak speed ~k/4), slot reuse.
- M4 state (2026-12-29, learner-reported unless noted): Customizable Sequencer Tracks plugin; BP_SeqTrack (RootTrack, Supports Blending, Supports Multiple Rows - needed because default HighPassPerRow evaluates one section per row without a blend type; Default Section = Transformations/BP_IdentitySection, Supported Sections = BP_PSurf_SinXToZSection with named params, Pack-style override). BP_SeqTrackInstance OnUpdate: 1 input -> slot D1, S=0; 2 inputs -> sorted by start, u from Get Start/End Frame Seconds, S from BPFL_Functions.S(u) using A's Fade Out K/Type. Time from C++ UTrackInstanceHelper::GetPlayheadTime(input) (OnUpdate runs before property setters, so not BP_Camera). MPC_Test: S, Time, D1/D2 Index, D1/D2 Parameters. Shaders/Test.ush: Deformer(...) overloads with real switch + skip when S==0 (material Switch node is arithmetic: 0*NaN); finite-difference h = 10 cm (h=1 jittered tall buildings; analytic grad is the robust fix). Lone clip plays at full strength; fades via identity clips (CLAUDE.md updated). MISSING: OnDestroyed reset in learner's BP. Reference copy by Claude (no credit): /Game/Blueprints/Reference/BP_SeqTrackInstance_Ref - learner preferred own version. Leftover BP_SeqSection redirectors to fix up before commit.
- 2026-12-29: OnDestroyed reset + commit done (learner-reported). Learner decisions: s(t) and fog R = plain keyed MPC scalars, no clip layers (CLAUDE.md updated); beat markers placed by hand as Sequencer marks for now (Python beat import dropped from M4). Layer B dropped by learner (CLAUDE.md, SYLLABUS, features updated). Marks readable in BP: Get Marks and Mark Ranges(Sequence) via Section->GetOuter x3 (MovieSceneSequenceExtensions.h:618). Decided: M11 = mark-driven pulses (labelled marks; section picks label, target param, width, direction, magnitude) + optional C++ drawing; no per-clip markers. Beats not in M4. SYLLABUS updated. Next: presets - design asked (child classes with defaults vs data assets, linked vs copied).
- M1 result: Shaders/Test.ush holds surface structs (_SinXtoZ: amplitude, wavelength, g(p)) + macro IMPLEMENT_P_SURF making overloaded PSurf(surface, pos) = WPO for p -> (x,y,g) + z*n, n from central differences (h=5 cm). Engine maps /Project itself; no C++ needed. Templates fail in materials (EnablesHLSL2021ByDefault=1, ShaderCompiler.cpp:3577). Reload loop: edit .ush, touch node, Apply. Song ignored in Content/Audio.
- M2 result (check passed 2026-12-24, verified by script): MPC_Test (time, amplitude, wavelength, period) feeds M_WPOTest, g = A*sin(2pi(x/L - t/T)), normals from DDX/DDY. S_Main: 60 fps, song on Audio track (starts frame 1, 1/60 s late - learner to decide), playback 0..15630. BP_Camera (CineCameraActor child, possessable, Camera Cut) has var time keyed linear (0,0)-(600,10) + Post-Infinity Linear; Sequencer calls setter SetTime (setter rule, TrackInstancePropertyBindings.cpp:641), which needs Call In Editor (AActor::ProcessEvent skips BP script in editor world, Actor.cpp:1523-1532). SetTime writes MPC time and SetActorLocation(start_pos + (velocity*T, 0, 0)); start_pos (0,0,200), velocity 500 cm/s scalar along +X only. Checked frames 0/600/3000/15000 -> x = 0/5000/25000/125000, MPC time = frame/60. BP var time is not written.
- Stand-in city (2026-12-24, built by Claude on request; no skill credit): Scripts/make_test_city.py (re-runnable, SEED) builds actor TestCity (47765 buildings, 24 ISM components = 3 subdivided meshes x 8 colour MIs in Content/TestCity) + TestCity_Ground (BP_DensePlane 20 x 4 km, 2500 x 500 steps = 8 m). Regenerated 2026-12-29 at 20 km long: actors at x = 10 km (CENTRE), city spans x 0..20 km, y +-2 km. Avenues 40 m wide along local x and y; towers only near the centre (x = 10 km). M_WPOTest got "Used with Instanced Static Meshes". Old M1 test actors moved to y-2.6 km, outliner folder M1_Tests.
- Open problems: Cesium has no UE 5.9 build yet (checked 2026-12-18). See M7. Plan: CesiumGeoreference origin at city centre (not tiles as plain actors). Origin param dropped for now (revisit for f pivots or M10). Idea for M10: one tileset per block from the M6 converter, each Cesium3DTileset actor moved (unverified).
- Scope change 2026-12-29 (features 24-26, SYLLABUS M6/M7b/M8/M12 updated): learner chose a draw-level twin for the mirror (each copy its own transform); strips 2-6 km wide, several parallel strips placed in sequence, fetched by a resumable setup script from a manifest. Motion blur: learner guessed velocity blur needs hand-computed vertex velocities; corrected (engine re-runs WPO with previous inputs; Previous Frame Switch + t_prev). Open question to learner: which MPC values need previous values. Unanswered: which transform the reference shows; mirror before/after deformations. M7b not yet in the cut order.
- Deadline: none; own pace. Most done by 2027-01-11 would be nice. Cuts if needed: syllabus order (M11, M10, AI pass).
- Last session: 2026-12-19. Kept Blueprint-template project (add C++ when M1 needs a module). Kept long path; fallback is building Cesium outside the project. VS Community 2026 (18.13) installed.

## Skills

0 new · 1 seen it · 2 did it with hints · 3 did it alone · 4 can explain and debug it

| Skill | Level | Evidence and gaps |
|---|---|---|
| Editor basics (levels, Details, Content Browser) | 1 | Finished UE5 Starter Course 2026; not tested yet |
| Git LFS | 2 | Wrote .gitattributes with !-exception, verified with check-attr and fresh clone. Anchored /Saved/ vs Saved/ explained correctly 2026-12-31. Gap: backslashes |
| Materials (graph, instances, unlit) | 2 | Self-reported: parameters, instances, roughness maps in starter course; untested here |
| HLSL, Custom node, `.ush` files | 2 | Wrote Custom node (pos,time -> float3 offset) for sine WPO; moved it to a .ush function with #pragma once; struct surfaces + macro-generated overloads for "generics" (worked example given). Gap: LWC / world pos inputs, time t not wired yet |
| World Position Offset, coordinate spaces, units | 2 | Built sin(X/500) WPO graph; knows WPO = f(p)-p and vertex sampling. Gap: Sine node Period, coordinate spaces |
| Material Parameter Collections | 2 | Built MPC_Test with 4 scalars and wired it with menu steps given; chose the parameters. Drives time from Sequencer |
| Post-process materials, scene depth | 0 | |
| Sequencer: tracks, keys, audio, camera | 2 | Built S_Main with an MPC track and linear keys from menu steps; explained Auto end tangents. Added song, set playback range, used Post-Infinity; possessable + Camera Cut from menu steps; keyed a BP setter var. Gap: Camera Cuts unaided |
| Sequencer: easing, blending, custom tracks | 2 | M4: wired Track/Section/TrackInstance BPs with menu steps; found Multiple Rows fix from the HighPassPerRow rule; predicted instance destruction outside sections. Gap: blend types, easing not used yet |
| Blueprints | 3 | Tutorial pole+ragdoll; built BP_DensePlane (reparent, override event, instance-editable vars) with a worked example. Built BP_Camera setter SetTime -> MPC; debugged with Print String; Call In Editor once named. Built c0 + v*T motion (vars, SetActorLocation) alone. Built clamped smoothstep fade in SetTime alone from a goal; velocity now a vector. Enum + Select + own function/macro done in M3. M4: BP function library (moved S(u)), casts, child classes with overrides (section per clip type) from concepts + names. Gap: member vs local state |
| Unreal Python | 0 | |
| Splines | 0 | |
| glTF, 3D Tiles, KTX2 | 0 | |
| Cesium for Unreal | 0 | |
| Profiling (frame time, VRAM) | 0 | |
| Movie Render Graph / Queue | 0 | |
| C++ language | 0 | Strong in other languages |
| Unreal C++ (UObject, modules, builds) | 2 | Added module, built in VS; wrote StartupModule + Build.cs dep + LoadingPhase with hints. M4: wrote a Blueprint Function Library (UCLASS/UFUNCTION, const& struct param, Build.cs deps) with hints; fixed include path/order errors from the log. Gaps: reading UBT log alone, Live Coding vs full build |
| Sequencer C++ (sections, channels, track editor) | 0 | |

## Features

todo · wip · works (passes its check) · done (committed, and I can explain it)

| # | Feature | Milestone | Status |
|---|---|---|---|
| 1 | Git + LFS on GitHub | M0 | done |
| 2 | Deformation f(x,y,z,t) written as text | M1 | done |
| 3 | Surface height g(x,y,t) that carries buildings with it | M1 | done |
| 4 | Live viewport update while scrubbing | M2 | done |
| 5 | Music on the timeline | M2 | done |
| 6 | Constant-velocity camera | M2 | done |
| 7 | Crossfades: variable length, selectable shape | M3 | done |
| 8 | Clips: drag, stretch, reorder, parameters, preset library | M4 | wip (clips + named params work; presets todo) |
| 10 | s(t) and fog distance as keyed MPC scalars | M4 | todo |
| 11 | Beat markers placed by hand (labelled marked frames) | M11 | todo |
| 12 | Sky matching the baked light (overcast, sunny) | M5 | todo |
| 13 | Fog that fades terrain into the sky, 2–10 km, culls beyond | M5 | todo |
| 14 | Compressed Helsinki tiles, small enough for the SSD | M6 | todo |
| 15 | Streamed tiles with automatic LOD, culling, memory budget | M7 | todo |
| 16 | Deformation working on real tiles | M7 | todo |
| 17 | Draft render of the whole song | M8 | todo |
| 18 | Draw a road, straighten it with s(t) | M9 | todo |
| 19 | Melbourne tiles with generated LODs | M10 | todo |
| 20 | City blocks rearranged into one continuous shot | M10 | todo |
| 21 | Beat-mark pulses on clip parameters; crossfade/pulses drawn on clips (optional) | M11 | todo |
| 22 | Final square render, safe to rotate | M12 | todo |
| 23 | AI detail pass | M12 | todo |
| 24 | Mirrored world: draw-level twin of tiles, own transform, shared memory | M7b | todo |
| 25 | Strip manifest (zip, URL, checksum, tools) + resumable setup script for a rented machine | M6 + M12 | todo |
| 26 | Streaky motion blur in the final render | M8 + M12 | todo |
