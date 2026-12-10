# QA — ep01-know-your-specs
Status: FAIL (pre-full-render) — sprites+SFX mixed; full MP4 remaining
Date: 2026-03-09

## Done
- [x] Full MP4 rendered → export/ep01-know-your-specs.mp4
- [x] Sprites sliced (52) + SFX pack (17) + mix.wav
- [x] Brief + EN script locked
- [x] Shotlist mapped to library (lab / board / props / sheets)
- [x] Female VO `en-US-JennyNeural` @ +40% → **111.86s** (~1:52)
- [x] Captions SRT/VTT/JSON synced to VO (34 cues)
- [x] Remotion `Ep01KnowYourSpecs` registered (1080×1920 / 3356f)
- [x] Hero crop fix (no full sheet / no “3D VOXEL ASSET” title)
- [x] Still QA frames: hook / battery / controller / payoff
- [x] Publish copy + monetization EP.02 cliffhanger

## Blockers
- `brand/sfx` wav files still `missing` — cues.yaml ready, mix pending
- Full MP4 not rendered yet

## Majors
- Sprite packs not frame-sliced yet (static hero crop; motion = Ken Burns + kinetic type)

## Minors
- Horizontal lab unused (OK for shorts cut)
- Caption pressure line fixed in JSON

## Next to PASS
1. Fill SFX pack → mix with VO
2. `npm run render` → export MP4
3. Optional: slice emotion/present/dance frames for real anim
4. Re-QA full render → publish
