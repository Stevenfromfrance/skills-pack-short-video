---
name: remotion-motion-short
description: >-
  Compose des shorts pédagogiques en Remotion (React) : motion design mixé à
  l'image réelle, kinetic type, transitions, 9:16. Use when building Remotion
  compositions, motion design for shorts, mixing photo/UI with animation, or
  rendering MP4 educational vertical video.
---

# Remotion Motion Short

Stack composition : **Remotion** + assets pixel + textures légères. Style : pédagogie claire, **pixel art 8-bit ingénieur**, perso lock.

## Setup projet (si absent)

```bash
# à la racine du monorepo vidéo ou dans projects/<slug>/
npx create-video@latest
```

Stub : `templates/remotion/`. Specs : `refs/platform-specs.md`.

## Conventions

```
src/
  Root.tsx
  compositions/Short<Slug>.tsx
  components/
    KineticType.tsx
    SafeFrame.tsx
    PhotoPlate.tsx
    TextureLayer.tsx
    CaptionBurn.tsx
  lib/
    timing.ts
    brand.ts
public/   # assets copiés depuis projects/<slug>/assets
```

- Composition id = `slug`
- `width: 1080`, `height: 1920`, `fps: 30`
- Durée = somme des shots (frames)

## Pattern pixel + motion

Chaque shot = calques ordonnés :

1. Fond palette world (`bg_deep` / lab wall)  
2. **PhotoPlate** = frame pixel (`plan_id`) — Ken Burns **très léger** (scale 1→1.04 max)  
3. Highlights motion (stroke pixel, pointer, flash CRT)  
4. Kinetic type (ON-SCREEN)  
5. Overlay grain **faible** (ne pas flouter les pixels)  
6. Captions (si burn-in)

Règles : `image-rendering`-équivalent = netteté pixel ; **nearest-neighbor** si resize CSS ; le frame pixel **enseigne**, le motion **dirige l’œil**.

## Timing

```ts
// lib/timing.ts — beats depuis shotlist.yaml
export const beats = {
  hook: [0, 90],
  b1: [90, 180],
  // …
} as const;
```

- Easing : `Easing.out(Easing.cubic)` pour entrées ; pas de bounce clownesque
- Type : stagger 2–4 frames / mot
- Coupures nettes ou whip soft 4–8 frames entre beats

## Kinetic type

- Fonts depuis `brand/` (jamais Inter/Roboto/Arial par défaut)
- Max 6–8 mots à l’écran
- Safe margins : voir `SafeFrame` (refs platform)
- Contraste : texte sur scrim semi-opaque si photo busy

## Composants minimum

| Component | Rôle |
|-----------|------|
| `SafeFrame` | guides 9:16 + UI chrome platforms |
| `PhotoPlate` | image + Ken Burns |
| `TextureLayer` | grain/overlays depuis manifest |
| `KineticType` | mots animés |
| `CaptionBurn` | sous-titres sync |

## Render

```bash
npx remotion render src/index.ts <CompositionId> out/<slug>.mp4 \
  --codec=h264 --image-format=jpeg --jpeg-quality=90
```

Thumbnails : frame hook + frame recap → `export/thumb-*.png`.

## Handoff

→ `audio-captions` si pas encore mux  
→ `visual-qa-copy` **avant** de déclarer final
