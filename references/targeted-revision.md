# Targeted Muse revision and comparison

Use this workflow when both the source and a Muse render are available, or when the user requests a targeted correction.

## Compare before editing the prompt

1. Probe both files with `ffprobe`; record duration, dimensions, frame rate and audio streams. Use common timestamps within both clips. If lengths differ, compare shared intervals and call out the mismatch.
2. Extract source and Muse frames at identical times. Sample the reported error window more densely (e.g. every 0.2–0.5 seconds); include opening and ending checkpoints when useful. Compare: framing/10% coordinates, camera vs subject motion, identity anchors, gesture direction and timing, light/skin texture, and sound only when listenable.
3. Generate a **single** side-by-side contact sheet with source on the left and Muse on the right for every timestamp. Default interval is 0.5 seconds and default layout is **5 timestamp pairs per row**. Each individual frame has an ASCII title such as `ORIG t=3.5s` or `MUSE t=3.5s`; do not use CJK labels if the installed font renders them as boxes. Keep each pair adjacent, with an optional thin red divider. Use `scripts/make_pair_sheet.py` rather than a three-column source/old/new layout. If the user gives another layout, follow that instruction.
4. Ground the diagnosis in visible frames. For directional gestures, specify both the side of the image (`frame-right` / viewer-right) and anatomical side when clear, e.g. `观众视角画面右侧（人物自身左手）`, then state the path and contact point. Explicitly forbid horizontal mirroring or side-switching when it is the failure mode. Do not assume “right hand” maps consistently in mirrored selfie footage; if uncertain, describe screen-side and motion path only.
5. State whether the named defect improved, remained, or worsened, and separate that from other measurable mismatches. Do not report a percentage as objective unless the user requested a score and the scoring method is explained.

## Revise narrowly

- Change only the 1–2 prompt sections that cause the observed deviation. Preserve all other prompt wording verbatim.
- Provide a short `改动对照` with the old instruction, revised instruction, and why the revision addresses the evidence.
- Then provide the **complete revised prompt ready to paste**, preserving its original tier/template and segment duration. If multiple segments, reuse the subject-lock paragraph exactly.
- If the failure is a known physical/model limitation (e.g. mirror-duplicate mismatch, tiny object manipulation, unstable spoken Chinese lip-sync), identify the specific element to simplify/remove or recommend post-production. Do not try to overcome it by adjective stacking.
- Do not make edits to the video or launch a generation unless the user explicitly asks; this skill is for analysis and prompt work.
