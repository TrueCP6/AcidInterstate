# Syllabus

Each milestone ends with something that runs. The videos are backup for when an explanation doesn't land, not homework.

**Order:** top to bottom, with two exceptions. M6 needs no Unreal, so it can run alongside anything. M7 jumps the queue as soon as Cesium works on 5.9 and M1 is done, because deforming real tiles is the biggest unknown.

**If time runs short, cut in this order:** M11, M10 (make it Helsinki only), AI pass in M12. M0–M8 alone give a finished video.

<!-- Claude: comments like this one are tutor notes. They contain answers and traps. Let me reach the trap, then ask about it. Don't quote these notes to me. -->

## M0 Project and version control

- **Learn:** project structure, what Unreal generates and what I author, LFS.
- **Build:** a C++ project with a short path on the SSD, a private GitHub repo, and the Claude panel connected.
- **Check:** a fresh clone opens in the editor, `git lfs ls-files` lists a `.uasset`, and Claude can name an actor in my open level.

<!--
- UE 5.9 needs Visual Studio 2022 17.14 or newer; Epic recommends 2026.
- C++ project because M1's .ush path mapping and M4/M11 need a module. Short path because of Windows path limits if Cesium is built from source.
- .gitattributes must be committed before the first asset. LFS: uasset, umap, wav, png, exr. Ignore: Binaries, Intermediate, Saved, DerivedDataCache, .vs, *.sln.
- Panel: npm install -g @agentclientprotocol/claude-agent-acp; Editor Preferences > General > Unreal Assistant > External Agent; restart the editor. Plugins: Unreal Assistant, Unreal MCP, All Toolsets.
- Every MCP tool goes through one `call_tool`, so "always allow" on it also allows every edit. Keep the mode on Manual.
- Also use this session to place my level in materials, HLSL and Blueprints with 2–3 questions.
-->

## M1 Deformation as text

- **Learn:** unlit materials, the Custom node, `.ush` files, World Position Offset, coordinate spaces.
- **Build:** a dense plane with some boxes on it, moved by an f and a g that live in `Shaders/`.
- **Check:** edit the `.ush` in VS Code, recompile, and the shape changes. With g, the boxes ride the surface without shearing off it.
- **Refs:** [Shader Graph Basics](https://www.youtube.com/playlist?list=PL78XDi0TS4lEBWa2Hpzg2SRC5njCcKydl), [Vertex Displacement](https://www.youtube.com/watch?v=sYLbdO3VB8c), [Custom HLSL](https://www.youtube.com/watch?v=qaNPY4alhQs), [VS Code setup for HLSL](https://www.youtube.com/watch?v=Cj8GfFoBYek) (chapter 1)

<!--
- WPO is an offset, not a position: output f(p) - p.
- World position must be the version that excludes material offsets, or it feeds back.
- Absolute world position is a large-world (double) type. Subtract the local origin before the Custom node.
- In 5.9 the engine maps <Project>/Shaders to /Project itself (LaunchEngineLoop.cpp:2570) if the folder exists at startup; mapping it again in StartupModule asserts. Material includes are pasted twice: every .ush needs #pragma once.
- Saving a .ush doesn't recompile by itself, and Apply reuses the cached file. Working loop in 5.9: edit the .ush, change anything in the Custom node, Apply (recompileshaders material didn't refresh the editor's copy).
- Vertex spacing limits the shortest visible wavelength. This returns in M7.
-->

## M2 Timeline, music, camera

- **Learn:** Sequencer tracks, sections and keys, Material Parameter Collections (MPC), curve interpolation.
- **Build:** a sequence with the song, a camera at constant velocity, and a ripple whose `t` and amplitude are driven from the timeline.
- **Check:** scrubbing updates the plane live. The camera's position at any time T equals c₀ + vT.
- **Refs:** [MPC in Sequencer](https://www.youtube.com/watch?v=YEDLu2wowk8), [Sequencer and cameras](https://www.youtube.com/watch?v=Kg_Vj9k_vAU), [Curves Editor](https://www.youtube.com/watch?v=aZUWcdR4Xik), [Audio tracks](https://www.youtube.com/watch?v=GWPRICw0S7E) (UE4, same idea)

<!--
- Default key interpolation isn't linear, so v isn't constant until that's changed.
- Adding or removing an MPC parameter recompiles every material that uses it. Plan the slot layout once, with M3 in mind: two clips per layer, not one.
-->

## M3 Crossfades

- **Learn:** blending functions and what their end slopes do to motion.
- **Build:** two overlapping animations on one layer, with a variable overlap length and several shapes S.
- **Check:** no jump at either end of the overlap at any length or shape. I can say which shapes also avoid a velocity jump, and prove it.

<!--
- Ask me for the conditions on S first: S(0)=0, S(1)=1, monotone; no velocity jump from the fade iff S'(0)=S'(1)=0.
- Linear: velocity jumps by |D(i+1) - D(i)|/L at each end. Let me see it on a fast camera.
- The raw logistic never reaches 0 or 1. With k=10 it starts at 0.0067, a 33 cm pop on a 50 m displacement. Normalise it.
- Normalised sigmoid with steepness k is exactly normalised tanh with steepness k/2, because σ(x) = (1 + tanh(x/2))/2. So they're one shape with a slider. Let me find this. Different shapes worth having: linear, smoothstep, smootherstep, sigmoid(k), ease-in, ease-out.
- Evaluate S outside the shader and send only w. Then shape choice costs nothing on the GPU and works for s(t) and fog too.
- The old sin²(πt) envelope is the special case of half-length fades with S(u) = sin²(πu/2), so nothing is lost.
- Blending two rotations linearly cuts the corner: with no rotation to φ, the radius at w=½ is cos(φ/2), so 0.71 at 90° and 0 at 180°. Crossfade the angle instead.
- Design question for me: when a clip is stretched, does the overlap stretch too or stay fixed in frames?
-->

## M4 Clip track in Blueprint

- **Learn:** Blueprints, the Customizable Sequencer Tracks plugin, section easing, Unreal Python.
- **Build:** a track whose sections are clips with their own type and parameters. Overlapping two clips crossfades them. Add a preset library. s(t) and fog are keyed MPC scalars (no clip layers). Beats and pulses are M11.
- **Check:** build 20 seconds of the song by dragging presets only, with no hand-set keys.
- **Refs:** [Custom track docs](https://dev.epicgames.com/documentation/unreal-engine/customizable-sequencer-track-in-unreal-engine), [Blueprint basics](https://www.youtube.com/watch?v=79MM83fnFUI), [Python setup](https://www.youtube.com/watch?v=R0FKwuvMD2A), [Python buttons](https://www.youtube.com/watch?v=JP_EOAGS634)

<!--
- The plugin is Beta and supports sections only, no keys inside them. So per-clip markers are number fields until M11.
- Sequencer already has overlap easing, built-in curves and a custom easing class (IMovieSceneEasingFunction, OnEvaluate). Ask me to look for it before building my own. The track needs Supports Blending on.
- Unverified: whether a section's easing weight and the current time can be read from Blueprint. UMovieSceneSection::EvaluateEasing is C++. A small C++ helper may be needed, which is a gentle first C++ task.
- Get Inputs returns all active sections. Don't assume their order; sort by start time.
- When the last clip ends, the slot must go back to zero deformation (OnInputRemoved / OnDestroyed), or the last frame sticks.
- Beats: librosa offline, then marked frames through the Sequencer Python API.
-->

## M5 Sky and fog

- **Learn:** HDRI skies, post-process materials, scene depth.
- **Build:** two skies with a blend between them, and fog that fades the scene into the sky behind it, with distance R(t) from the timeline.
- **Check:** far boxes disappear into the sky with no visible edge while the camera turns and R changes.
- **Refs:** [HDRIs](https://www.youtube.com/watch?v=Reu26Jzyy4g), [Post-process effects](https://www.youtube.com/playlist?list=PL78XDi0TS4lGORvoEKCyw_6dO9tzlu6Ox)

<!--
- Scene depth is measured along the camera axis, not radially. Uncorrected, fog slides as the camera turns. Divide by the cosine of the view angle.
- output = lerp(scene, sky(view direction), F(distance / R)). The sky sample must match the sky dome exactly, including exposure and tonemapping order.
- Use fixed exposure, or unlit tiles and the sky will drift apart.
- Rotate the HDRI so its sun matches the shadows baked into the tiles. Helsinki and Melbourne differ, so blend at the boundary.
- Beyond R: collapse vertices in the material, and switch off whole blocks past R plus a margin.
-->

## M6 Helsinki converter (Python, no Unreal)

- **Learn:** glTF, the 3D Tiles tree, texture and mesh compression.
- **Build:** a resumable script that turns OBJ zips into `.glb` files plus a `tileset.json`, for a strip (2–6 km wide) given by its bounds. It writes a manifest into git (zip, URL, checksum, tool versions and flags) from which a setup script can fetch and rebuild the same strips on another machine.
- **Check:** one zip converts and loads in a 3D Tiles viewer. I have a measured GB per km² and know whether the part I need fits on the SSD. Deleting a strip's output and rebuilding it from the manifest alone gives identical files.
- **Shortcut:** this teaches the least Unreal, so it's the best place for "just do it".

<!--
- Where the disk space is: about 800 GB unpacked, of which 680–720 GB is OBJ text and only 80–120 GB is JPEG. Mesh compression saves the disk. Texture compression mainly saves VRAM and load stutter.
- KTX2 has two modes: ETC1S (small, blockier) and UASTC (better, can be larger than the JPEG). Compare both on one tile before the batch.
- gltfpack (native build, not npm) reads OBJ directly. -cc for mesh, -tc for ETC1S, -tu for UASTC. Use the EXT meshopt variant: cesium-native lists EXT_meshopt_compression, not KHR.
- gltfpack defaults: 14-bit positions can open cracks at tile borders; 12-bit UVs are too coarse for textures above 4096 px. Raise -vp and -vt.
- Helsinki has 9 levels, L13–L21. Parent of L19_000123 is L18_00012, so the tree comes from the file names. Refinement is REPLACE.
- Axes: OBJ is z-up, glTF is y-up, 3D Tiles rotates glTF back to z-up.
- Read from the HDD, write to the SSD. Convert only blocks on the camera path.
- Resumable: each step writes to a temp name and renames when done; a step is skipped when its output exists and its checksum matches. A half-downloaded zip must not count as done.
- Identical rebuild needs pinned tool binaries (gltfpack, KTX encoder) and fixed flags, recorded in the manifest. Watch for timestamps or thread-order nondeterminism in outputs.
- A strip's bounds cut through zips: the manifest needs zip -> tiles used, not just zips.
- Each strip becomes its own tileset so M10 can place strips as actors.
-->

## M7 Real tiles in Unreal

- **Learn:** Cesium tilesets, tile materials, streaming limits, profiling.
- **Build:** one Helsinki block with my deformation material, and a controller that adjusts tile quality to stay within a VRAM budget.
- **Check:** my M4 clips play on the real city. VRAM stays under the budget for a full fly-through, and nothing disappears at the screen edges.
- **Refs:** [Cesium setup](https://www.youtube.com/watch?v=6FiuBMMILzg) (5.7), [Local data](https://cesium.com/docs/tutorials/cesium-unreal-adding-local-data/), [Tile materials](https://cesium.com/learn/unreal/unreal-edit-materials/)

<!--
- Check for a 5.9 build first: https://github.com/CesiumGS/cesium-unreal/releases. On 2026-12-18 the latest (2.32.0) covered 5.6–5.8 only, but main already had a 5.9 compile fix. 5.6, 5.7 and 5.8 each got a build within about a month of release, so early January is likely but not announced.
- Fallback: build main from source (VS, CMake, short path, Release build of cesium-native). Don't move the project to 5.8: assets saved in 5.9 won't open there.
- Cesium culls and picks LOD from undeformed tiles. Set the material's max offset to the largest displacement; turn off frustum culling where a warp is large.
- Photogrammetry meshes are adaptive: a flat street can be a few big triangles. Short wavelengths will facet, and neighbouring LODs can crack apart. Test this before designing an animation library.
- Budget controller: read texture memory, nudge Maximum Screen Space Error. Memory grows like H² ln(R/d₀), so fog distance is cheap and resolution is expensive.
- Turn off physics meshes. Forbid Holes avoids blank areas. A larger cache helps scrubbing.
-->

## M7b Mirrored world

- **Learn:** how Cesium turns tiles into components, drawing one mesh from several components, per-primitive data in materials.
- **Build:** a twin of a tileset drawn with its own transform, sharing the original's meshes and textures (my choice: duplicate at the drawing level, so each copy can get a different transform).
- **Check:** recreate the reference shot (rotated copy overhead). VRAM with the twin is within a few % of without. The twin has no holes or LOD pops in a full fly-through.

<!--
- Can be prototyped on TestCity before Cesium has a 5.9 build: a second set of ISM components using the same meshes.
- Trap 1: Cesium selects tiles and LOD only for the cameras it knows. The twin shows holes where the original is off-screen, and the wrong LOD where the twin is nearer than the original. Fix: give Cesium a second camera at T⁻¹(camera) (same idea as the M9 note). Unverified API (CesiumCameraManager?); check when Cesium 5.9 exists. For the reference shot (180° about the flight line, camera on it) the frustum maps to itself, so the trap only shows with other transforms.
- Trap 2: WPO runs in world space after T, so the twin is deformed at its new location, not a copy of the deformed original. Reopens the "Order" decision in CLAUDE.md. To deform in the original's frame, pass T (or a copy index) as custom primitive data and evaluate D at T⁻¹p, then map the offset by T's linear part.
- Reflections (det T < 0) are fine: the engine flips culling per primitive (PrimitiveSceneProxy.h:744 IsLocalToWorldDeterminantNegative).
- The reference image is point-symmetric about the screen centre: a 180° rotation about the camera axis (det +1), not a plane mirror. Ask the learner before saying so.
- Unverified: whether Cesium has a tile-loaded/unloaded hook to create and destroy twin components; fallback is syncing each frame from the tileset actor's child components (mesh, materials, visibility).
- Cost: draw calls and vertex/pixel work ~2× for the twin; memory shared.
-->

## M8 Draft render

- **Learn:** Movie Render Graph or Queue, motion blur (post-process velocity blur vs accumulated sub-frames).
- **Build:** the whole song, rough, at low resolution. A 2-second motion blur test at temporal sample counts N = 1, 4, 16, with velocities that include the deformation.
- **Check:** a complete video I can watch. I pick the three worst problems; they set the order for the rest. I pick the smallest N whose streaks I can't tell from N = 16, and know the render time it costs for the whole song.
- **Refs:** [5.8 render layout](https://www.youtube.com/watch?v=USwevbYIHJo), [Movie Render Queue](https://www.youtube.com/watch?v=x17itF_1OaA)

<!--
- In capture mode Cesium waits for every tile each frame, so output has no pop-in but renders slowly.
- Square output: Cesium can't read the render size from Movie Render Queue, so set it through CesiumCameraManager.
- Motion blur: MRG gives each temporal sample 1/N of the shutter's post-process blur (MovieGraphCoreTimeStep.cpp:518 MotionBlurFraction = Amount / N), so small N + velocity blur is a built-in hybrid.
- WPO velocity: Project Settings > Rendering > Optimizations > "Output velocities due to vertex deformation" (r.Velocity.EnableVertexDeformation), plus a Previous Frame Switch node feeding t_prev. MPCs have no previous-frame values in 5.9.
- Trap: every time-varying MPC value needs a previous value (w, clip params), and a slot reload at a clip boundary makes current and previous params belong to different clips -> one-frame velocity spike. Let the learner find which values.
- Post-process blur limits: only what's on screen can be smeared (edges, disocclusion), long smears get noisy, Max is capped at 100 % of screen width (Scene.h:2409).
-->

## M9 Road straightening

- **Learn:** splines, texture arrays, baking data with Python.
- **Build:** a spline along a real road, a baked displacement for several values of s, and the shader lookup.
- **Check:** s(t) straightens the road smoothly, nearby buildings move rigidly with it, and layers A and B still play on top.
- **Refs:** [Splines](https://www.youtube.com/watch?v=HBINHLSfFoE)

<!--
- Derive it with me, every step: arc length u, tangent angle θ(u), κ = θ'. Scale curvature: θ_s(u) = θ(u₀) + (1-s)(θ(u) - θ(u₀)). Integrate (cos θ_s, sin θ_s) to get γ_s. |γ_s'| = 1, so length is preserved.
- Near the road: p = γ(u) + w n(u) maps to γ_s(u) + w n_s(u). Valid only for |w| < 1/κ_max.
- Outside the corridor: solve ΔD = 0 with D given on the edge and D → 0 far away. Check det(I + ∇D) > 0 for folds.
- D is nonlinear in s, so bake about 9 slices and interpolate.
- Put u₀ near the camera. Displacement grows with distance from it.
- Half-float textures step by 0.5 m at 512 m. Use 32-bit or store scaled values.
- LOD: give Cesium a second camera at the un-warped position, or turn off culling on those blocks.
-->

## M10 Melbourne and the one-shot layout

- **Learn:** mesh simplification, texture atlases, placing tilesets as actors.
- **Build:** Melbourne blocks with generated LODs, and both cities laid out along the flight line.
- **Check:** one unbroken shot crosses from one city to the other with no visible seam.

<!--
- Melbourne has no LODs, up to 2 GB of OBJ and about 12,000 small JPEGs per tile. Atlasing is the hard part. Off-the-shelf Obj2Tiles would take weeks on this CPU; use meshoptimizer or gltfpack -si.
- Convert only blocks on the camera path.
- Constant v means timecode equals distance, so blocks can be laid out by timecode. Hide the seam with fog or a g pulse.
-->

## M11 Beat pulses and clip drawing

- **Learn:** reading Sequencer marks from Blueprint, smooth pulse shapes; optionally C++ basics, Unreal's C++ conventions and Sequencer's section and track editor classes.
- **Build:** beats placed by hand as labelled marked frames. Each clip picks a mark label and a target parameter, with pulse width, direction and magnitude; marks near the playhead add a smooth bump to that parameter. Optional (quality of life, not needed for the video): a C++ track editor that draws the crossfade and pulses on the clips.
- **Check:** move a mark onto a beat and the pulse moves with it; a clip only pulses on marks with its label; no pop at either edge of a pulse.
- **Refs:** [The Cherno C++](https://www.youtube.com/playlist?list=PLlrATfBNZ98dudnM48yfGUldqGD0S4FFb), [Unreal C++](https://www.youtube.com/watch?v=GNABEvIaa08), [Plugins](https://www.youtube.com/watch?v=uT1aatDQ_HI), [Editor modules](https://www.youtube.com/watch?v=9iDJX7NCZGc), [Custom tracks](https://xanderbert.github.io/2025/05/16/CreatingCustomTracksForTheSequencer.html)

<!--
- Marks: Get Marks and Mark Ranges(Sequence) (MovieSceneSequenceExtensions.h:618); sequence = Section -> Get Outer Object x3 -> Cast To MovieSceneSequence. Display-rate frames. Cache in OnInitialize.
- Pulse traps: use a bump that is smooth at both ends; width of several frames (1 frame = 16.7 ms); decide sum vs max for close marks; pulsing wavelength/period shifts phase by ~d*dL/L^2 (d = distance from camera, up to fog range), amplitude-like params are safe.
- Decided 2026-12-29: no per-clip markers, stretching a clip does not move pulses; marks stay with their sequence.
- Optional drawing: editor module with FMovieSceneTrackEditor / ISequencerSection::OnPaintSection; best reference is the Customizable Sequencer Tracks plugin source.
-->

## M12 Final render

- **Learn:** rendering on a rented machine, memory limits at high resolution.
- **Build:** the setup script that fetches and rebuilds the tiles from the M6 manifest on the rented machine, the final square frames with the motion blur chosen in M8, then the AI pass.
- **Check:** a fresh machine with only the git repo builds the tiles unattended. The rotated output has no empty corners, and a 10-second test on the rented machine matches my PC.

<!--
- Square side must be at least the output's diagonal. 3840 covers up to about 3347×1883 at 16:9. Full 4K UHD needs 4406, so render 4416.
- 3840 px needs about 12.6× the tiles of a 1080p preview at the same quality setting.
- DLSS 5 runs inside the engine, not on finished video. In November 2026 there was no public Unreal plugin. Re-check, or use a video enhancer on the frames.
- Tiles are rebuilt from the manifest, not uploaded: budget download + conversion time (billed per hour), and run the setup script before opening the editor, not on project open.
-->
