# Plan correctifs audit EP.01

Source: `audit_video_ebike_cursor.md`

## Décisions

| Problème | Action |
|----------|--------|
| Clash 3D vs pixel | **Option B** : props dans panneau HUD droite (pas sur le visage) |
| TTS robotique / loops | Script nettoyé + **Chatterbox** re-clone (pas ElevenLabs — skill local) |
| Texte "3D VOXEL" | Heroes sprites + bandeau top cover sur env |
| Collisions UI | Zones strictes + captions dynamiques + titres séparés |
| Hub vs moteur industriel | **Hub motor only** sur beat motor |
| Sound design | Bed lo-fi ducked −26 dB + SFX existants |

## Zones layout (1080×1920)

- Character: x 0–48%, bottom-safe
- HUD props: x 52–96%, y 18–55%
- Section title: y ~62–70%
- Captions: y 78–90%

## Status
- Layout HUD + captions + hub-only + bed: DONE
- TTS script cleaned + re-cloned + paced: DONE
- MP4 re-rendered: DONE
