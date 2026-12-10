---
name: audio-captions
description: >-
  Assemble le mix final (VO locale + SFX/mèmes + musique) et les sous-titres
  SRT/VTT/JSON sync Remotion/FFmpeg. Use when mixing audio, captions, subtitles,
  soundtrack beds, or final sync after local-voiceover and sfx-meme-pack.
---

# Audio & Captions (mix final)

Prérequis : `local-voiceover` a produit `vo.wav` ; `sfx-meme-pack` a produit `cues.yaml` (si enrichissement).

## Livrables

```
projects/<slug>/audio/
  vo.wav
  cues.yaml          # optionnel mais recommandé
  music.mp3          # bed optionnel
  mix.wav            # VO + SFX (+ music)
projects/<slug>/captions/
  captions.srt
  captions.vtt
  captions.json      # [{startFrame, endFrame, text, emphasis?}]
```

## Ordre de mix

1. VO normalisée (`local-voiceover`)
2. Appliquer cues SFX → pré-mix (`sfx-meme-pack` scripts)
3. Ajouter musique bed −18 à −22 dB sous VO
4. Loudness globale courte (~ −14 LUFS)
5. Générer captions depuis le texte VO + timestamps

```bash
# SFX sur VO
bash .cursor/skills/sfx-meme-pack/scripts/mix_cues_preview.sh \
  projects/<slug>/audio/vo.wav \
  projects/<slug>/audio/cues.yaml \
  projects/<slug>/audio/mix-sfx.wav

# Bed musique (exemple)
ffmpeg -y -i projects/<slug>/audio/mix-sfx.wav -i projects/<slug>/audio/music.mp3 \
  -filter_complex "[1]volume=-20dB[m];[0][m]amix=inputs=2:normalize=0[mix]" \
  -map "[mix]" projects/<slug>/audio/mix.wav
```

## Captions

- Source : `captions.json` @ 30fps
- Max **42 car.** / ligne, **2 lignes**
- Découpe sur groupes de sens
- Emphasis = mots pédagogiques (couleur brand)
- Burn-in Remotion souvent préférable TikTok ; softsubs OK YouTube

```json
[
  {"startFrame": 0, "endFrame": 45, "text": "Tu fais cette erreur ?", "emphasis": ["erreur"]},
  {"startFrame": 45, "endFrame": 90, "text": "Voici la règle.", "emphasis": ["règle"]}
]
```

## Sync

- Captions alignées sur VO (±2 frames)
- SFX cues cohérents avec cuts Remotion
- Mux :

```bash
ffmpeg -i video_silent.mp4 -i mix.wav -c:v copy -c:a aac -shortest export/<slug>.mp4
```

## Handoff

→ `visual-qa-copy` (frames + écoute casque)
