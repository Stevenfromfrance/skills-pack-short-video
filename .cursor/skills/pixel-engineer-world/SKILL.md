---
name: pixel-engineer-world
description: >-
  Art direction du monde HD pixel/voxel ingénieur pour shorts pédagogiques :
  palette, props EV, lab 9:16/16:9, plans caméra, prompts lock. Use when
  illustrating concepts in pixel art, engineer lab scenes, EV props, or locking
  visual style for educational shorts.
---

# Pixel Engineer World

Monde : **HD pixel / voxel ingénieur** (library user).  
Source : `brand/library/inventory.yaml` + `brand/world/`.

Charger avant illustration. Perso : `character-bible`. Compose : `sprite-compositor`.

## Source de vérité

```
brand/library/inventory.yaml
brand/world/world.yaml
brand/world/palette.yaml
brand/world/camera-plans.yaml
brand/world/props-catalog.yaml
brand/world/environments/
brand/character/
```

## Règles absolues

1. Matcher les assets library — pas de redesign
2. Style HD pixel / voxel (outlines + block shading), pas photoreal
3. Props souvent sur **fond noir** pour compositing
4. Fonds : lab vertical (shorts), lab horizontal (wide), chalkboard
5. Chaque plan **enseigne** via perso + prop
6. Plans caméra catalogue uniquement

## Illustrer un propos

| Intention | Plan | Library |
|-----------|------|---------|
| Hook / erreur | `MS_gesture` + emotion_fail | perso sheet expressions |
| Concept | `WS_diagram` | chalkboard OU lab + present |
| Démo pièce | `PROP_insert` / `MS_workbench` | props motors/power/… |
| Scooter / système | `WS_lab` | vehicle-escooter + lab |
| Recap | `MS_hero` | talk_gesture |
| CTA | `CU_wink_endcard` | dance_viral |

## Prompt lock (nouveaux assets seulement)

```
STYLE LOCK — HD pixel / 3D voxel pixel-art engineer world (series locked).
Match brand/library assets exactly. Clean block shading, dark outlines,
top-left light, props often on pure black. No photorealism, no soft anime,
no random redesign. Lab/garage EV-mechanic setting.
Vertical 9:16 unless using horizontal lab plate. Subject in center safe zone.
```

```
Negative: photorealistic, blurry, soft gradient skin, CGI product photo,
watercolor, watermark, extra fingers, purple neon spam,
different heroine design
```

+ `brand/character/prompt_lock.txt`

## Priorité

1. Réutiliser inventory  
2. `sprite-compositor`  
3. Générer seulement si trou (même lock)

## Handoff

→ `sprite-compositor` → `remotion-motion-short`
