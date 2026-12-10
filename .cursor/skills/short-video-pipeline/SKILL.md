---
name: short-video-pipeline
description: >-
  Orchestre la production complète d'une short pédagogique de l'idée à la
  publication et monétisation (script, assets, textures, Remotion, QA, export,
  post). Use when the user wants a video A to Z, a short from an idea, full
  pipeline, or says créer une short / produire une vidéo / de A à Z.
---

# Short Video Pipeline (A→Z)

Point d’entrée unique. Ne saute aucune étape bloquante. Langue sortie : **français** sauf demande contraire. Format : **9:16, 1080×1920, 30fps, 15–60s**.

## Skills à charger dans l’ordre

1. `brand-kit-video` — identité
2. `pixel-engineer-world` + `character-bible` — **style & perso lock** (`refs_locked: true`)
3. `pedagogical-script` — script + shot list (chaque beat → `plan_id` + anim pack)
4. `sprite-compositor` — compose library (env + perso sheets + props)
5. `asset-factory` — uniquement si nouvel asset manquant (même style lock)
6. `texture-pack` — overlays légers (sans flouter le pixel)
7. `remotion-motion-short` — composition (scale nearest-neighbor)
8. `local-voiceover` — VO locale (anti-ElevenLabs)
9. `sfx-meme-pack` — whoosh / meme / troll cues
10. `audio-captions` — musique / captions / sync mix
11. `visual-qa-copy` — **gate bloquante** (visuel + perso + audio)
12. `publish-monetize` — post + monétisation

Réfs : `brand/library/inventory.yaml`, `brand/character/animation-catalog.yaml`, `refs/pipeline-checklist.md`.

## Brief minimal (demander si manquant)

Copier et remplir :

```yaml
sujet: ""
savoir_a_transmettre: ""  # 1 idée claire
audience: ""
duree_cible_s: 30
plateformes: [tiktok, youtube_shorts, reels]
ton: pedagogique-direct  # ou energique / calme / premium
visuel: hd-pixel-voxel-engineer
character: ingeniere-01
library: brand/library/inventory.yaml
cta: ""  # follow / save / lien / commentaire
contraintes: ""
```

Si l’utilisateur donne seulement une idée, déduire le reste et **confirmer en 3 puces** avant de produire.

## Workflow (checklist)

```
Progress:
- [ ] 0 Brief validé
- [ ] 1 Script + hook + CTA (pedagogical-script)
- [ ] 2 Shot list + asset brief
- [ ] 3 Assets générés / sourcés (asset-factory)
- [ ] 4 Textures appliquées (texture-pack)
- [ ] 5 Composition Remotion (remotion-motion-short)
- [ ] 6 Voiceover locale (local-voiceover)
- [ ] 7 SFX / meme / troll cues (sfx-meme-pack)
- [ ] 8 Captions + mix final (audio-captions)
- [ ] 9 QA visuelle + texte + audio PASS (visual-qa-copy)
- [ ] 10 Render MP4 + thumbnails
- [ ] 11 Pack publish + monétisation
```

## Règles d’efficacité

- **1 idée = 1 short.** Pas de digressions.
- Style cible : **pédagogie + pixel art 8-bit ingénieur** + perso lock (`character-bible`). Motion = kinetic type + cuts ; pas photoreal.
- Aucune export « final » sans **QA PASS**.
- Chaque livrable écrit dans le projet :

```
projects/<slug>/
  brief.yaml
  script.md
  shotlist.yaml
  assets/
  textures/
  remotion/   # ou lien vers app Remotion
  audio/          # vo.wav, cues.yaml, mix.wav, sfx/
  captions/
  qa-report.md
  export/
  publish/
```

## Gate QA (bloquante)

Avant render final et publish :

- Orthographe / grammaire FR OK
- Safe zones plateformes OK
- Contraste texte OK
- Perso = refs (`consistency-checklist`)
- Pixels nets (pas d’upscale soft)
- Pas de overflow / clipping
- Sync captions ±2 frames
- VO claire (−14 LUFS), SFX sous la VO, pas de clipping
- Durée dans la cible

Si FAIL → corriger → re-QA. Ne jamais « publier quand même ».

## Livrable final utilisateur

1. `export/<slug>.mp4` (+ versions plateforme si besoin)
2. `export/thumb-*.png`
3. `publish/copy.md` (titre, description, hashtags, pins)
4. `publish/monetization.md` (prochaine action revenue)
5. Checklist post cochée

## Anti-patterns

- Sauter le script pour « coder direct »
- Texte inventé non relu
- Assets flous / ratios faux
- Motion sans ancrage image réelle pédagogique
- Publier sans pack copy / CTA
