---
name: brand-kit-video
description: >-
  Définit et applique l'identité visuelle d'une série de shorts (couleurs,
  fonts, logo, motion tokens, textures). Use when setting brand kit, series
  identity, colors, typography, logo placement, or visual consistency across
  educational video episodes.
---

# Brand Kit Vidéo

Sans brand kit, chaque short part dans une direction différente. Charger en premier dans le pipeline.

## Fichiers (`brand/`)

```
brand/
  brand.yaml
  colors.yaml
  typography.yaml
  logo/
  fonts/
  textures/          # via texture-pack
  voice/             # TTS profile
  sfx/               # meme/troll packs
  world/             # pixel engineer art system
  character/         # main character bible + refs
  motion-tokens.yaml
  do-dont.md
```

## `brand.yaml` (créer si absent)

```yaml
series_name: ""
tagline: ""
voice: pedagogique-direct  # ton VO
language: fr
address: tu  # tu | vous
logo_path: brand/logo/mark.svg
default_platforms: [tiktok, youtube_shorts, reels]
visual_direction: >
  Pixel art 8-bit ingénieur + personnage lock (character-bible).
avoid:
  - photorealism
  - purple-on-white gradients
  - Inter/Roboto/Arial
  - glow spam
  - redesigning the heroine
```

## Couleurs

```yaml
# colors.yaml
bg: "#0E1116"
fg: "#F5F2EA"
accent: "#E4572E"      # 1 accent fort
accent_2: "#3A7D7C"
scrim: "rgba(0,0,0,0.45)"
success: "#2F9E44"
warning: "#F08C00"
```

Choisir une direction claire ; **éviter** les clichés purple/cream AI.

## Typo

```yaml
# typography.yaml
display: ""   # titre kinetic — fichier dans brand/fonts/
body: ""      # captions
mono: ""      # code / UI tech si besoin
rules:
  on_screen_max_words: 8
  caption_max_chars: 42
```

Si fonts absentes : proposer 2 paires open-source expressives et les installer dans `brand/fonts/`.

## Motion tokens

```yaml
# motion-tokens.yaml
fps: 30
enter_frames: 12
exit_frames: 10
stagger_frames: 3
ken_burns_scale: [1.0, 1.08]
easing: out-cubic
grain_opacity: 0.12
```

## Logo

- Coin **hors** safe chrome (souvent bas-gauche ou haut selon plateforme)
- Opacity 0.7–1 ; taille discrète
- Pas de logo sur le hook si ça masque le sujet

## Do / Don’t

Écrire `brand/do-dont.md` avec 5 exemples concrets de la série.

## Art system

- Monde : skill `pixel-engineer-world` → `brand/world/`
- Perso : skill `character-bible` → `brand/character/`
- Tant que `refs_locked: false`, prioriser l’ingest des refs user avant une grosse prod.

## Handoff

Tous les skills suivants lisent `brand/` avant de générer assets / Remotion / copy.
