# Progress

Claude: edit in place and keep this under 80 lines. Replace old notes, don't append a log.

## Now

- Milestone: M3 (crossfades), in progress. Step 1 (theory) passed 2026-12-25: learner derived start kick = |(D_{i+1}-D_i) S'(0)/L| given S(0)=0, S(1)=1; end kick and 50 m example were given to them. Step 2 design agreed: S evaluated in BP_Camera, only w sent to the MPC (learner first also wanted L, a, u there), learner's S = 3u^2-2u^3; two clip slots per layer (type + params each), told to them. Step 3 passed 2026-12-25, verified by script (S = 0 / 0.5 / 1 at frames 348 / 363 / 378, clamped outside): BP_Camera vars start_B, end_A (s) -> u clamped -> S written to MPC_Test in SetTime; M_WPOTest has two Custom nodes (clip B = amplitude1, wavelength1, period1; x_0 shared) + a third doing the mix. Camera velocity is now a vector. Step 4 passed 2026-12-26: enum E_S_Shape (smoothstep, linear, sigmoid) + function S(u) in BP_Camera; learner normalised the sigmoid as (sig(u)-1/2)/(1-2sig(0))+1/2 after a hint (first left it raw, thinking a pop was unavoidable). S(u) takes u, k, shape as inputs again. k=0 still gives 0/0. M3 explain-back done 2026-12-26; gaps: did not name the cost of large k (peak speed ~k/4), and slot reuse (only the finished slot is reloaded, so w's direction alternates or the clips shift down). M3 not committed yet; next M4. For M4 (5.9 source): section easing has HermiteCubicInOut = smoothstep and a Custom option; CustomizableSequencerTracks passes BP the Section but not Context (time), so a small C++ helper is likely. M2 closed 2026-12-24 at learner's request, committed (a60a406). M2 explain-back gaps: Call In Editor said to 'call' SetTime (it only lets the BP body run in the editor world; Sequencer always calls it); with Auto keys said c0+vT 'formula wrong' (formula is fine, T(frame) becomes cubic); MPC recompile = layout change (5th scalar needs a new float4), not 'more parameters' in general. M1 closed 2026-12-23, committed (aa344fb).
- M1 result: Shaders/Test.ush holds surface structs (_SinXtoZ: amplitude, wavelength, g(p)) + macro IMPLEMENT_P_SURF making overloaded PSurf(surface, pos) = WPO for p -> (x,y,g) + z*n, n from central differences (h=5 cm). Engine maps /Project itself; no C++ needed. Templates fail in materials (EnablesHLSL2021ByDefault=1, ShaderCompiler.cpp:3577). Reload loop: edit .ush, touch node, Apply. Song ignored in Content/Audio.
- M2 result (check passed 2026-12-24, verified by script): MPC_Test (time, amplitude, wavelength, period) feeds M_WPOTest, g = A*sin(2pi(x/L - t/T)), normals from DDX/DDY. S_Main: 60 fps, song on Audio track (starts frame 1, 1/60 s late - learner to decide), playback 0..15630. BP_Camera (CineCameraActor child, possessable, Camera Cut) has var time keyed linear (0,0)-(600,10) + Post-Infinity Linear; Sequencer calls setter SetTime (setter rule, TrackInstancePropertyBindings.cpp:641), which needs Call In Editor (AActor::ProcessEvent skips BP script in editor world, Actor.cpp:1523-1532). SetTime writes MPC time and SetActorLocation(start_pos + (velocity*T, 0, 0)); start_pos (0,0,200), velocity 500 cm/s scalar along +X only. Checked frames 0/600/3000/15000 -> x = 0/5000/25000/125000, MPC time = frame/60. BP var time is not written.
- Stand-in city (2026-12-24, built by Claude on request; no skill credit): Scripts/make_test_city.py (re-runnable, SEED) builds actor TestCity (8453 buildings, 24 ISM components = 3 subdivided meshes x 8 colour MIs in Content/TestCity) + TestCity_Ground (BP_DensePlane 4x4 km, 500 steps = 8 m). Avenues 40 m wide along x and y through origin; towers near centre. M_WPOTest got "Used with Instanced Static Meshes". Old M1 test actors moved to y-2.6 km, outliner folder M1_Tests.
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
| HLSL, Custom node, `.ush` files | 2 | Wrote Custom node (pos,time -> float3 offset) for sine WPO; moved it to a .ush function with #pragma once; struct surfaces + macro-generated overloads for "generics" (worked example given). Gap: LWC / world pos inputs, time t not wired yet |
| World Position Offset, coordinate spaces, units | 2 | Built sin(X/500) WPO graph; knows WPO = f(p)-p and vertex sampling. Gap: Sine node Period, coordinate spaces |
| Material Parameter Collections | 2 | Built MPC_Test with 4 scalars and wired it with menu steps given; chose the parameters. Drives time from Sequencer |
| Post-process materials, scene depth | 0 | |
| Sequencer: tracks, keys, audio, camera | 2 | Built S_Main with an MPC track and linear keys from menu steps; explained Auto end tangents. Added song, set playback range, used Post-Infinity; possessable + Camera Cut from menu steps; keyed a BP setter var. Gap: Camera Cuts unaided |
| Sequencer: easing, blending, custom tracks | 0 | |
| Blueprints | 3 | Tutorial pole+ragdoll; built BP_DensePlane (reparent, override event, instance-editable vars) with a worked example. Built BP_Camera setter SetTime -> MPC; debugged with Print String; Call In Editor once named. Built c0 + v*T motion (vars, SetActorLocation) alone. Built clamped smoothstep fade in SetTime alone from a goal; velocity now a vector. Enum + Select + own function/macro done in M3. Gap: function libraries |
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
| 2 | Deformation f(x,y,z,t) written as text | M1 | done |
| 3 | Surface height g(x,y,t) that carries buildings with it | M1 | done |
| 4 | Live viewport update while scrubbing | M2 | done |
| 5 | Music on the timeline | M2 | done |
| 6 | Constant-velocity camera | M2 | done |
| 7 | Crossfades: variable length, selectable shape | M3 | works |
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
