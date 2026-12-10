---
name: texture-pack
description: >-
  Construit et applique un pack intégral de textures pour shorts (grain, papier,
  verre, UI glass, gradients, overlays, masks) cohérent avec le brand kit. Use
  when creating texture packs, overlays, grain, surfaces, material libraries,
  or visual finish for motion/educational shorts.
---

# Texture Pack (intégral)

Un pack = identité tactile de la série. Appliquer **partout** pour éviter le look « slide PowerPoint ».

## Structure dossier

```
brand/textures/          # pack global réutilisable
  manifest.yaml
  grain/
  paper/
  fabric/
  glass/
  metal/
  concrete/
  gradients/
  overlays/              # light leaks, vignette, dust
  masks/
  ui/                    # glassmorphism panels, cards (usage interaction only)
projects/<slug>/textures/  # overrides episode
```

## `manifest.yaml`

```yaml
pack_id: series-core-v1
mood: clean-pedagogic  # ou filmic | editorial | tech-matte
palette_ref: brand/colors.yaml
items:
  - id: grain-subtle
    path: grain/subtle-2k.png
    blend: overlay
    opacity: 0.12
    usage: [global]
  - id: paper-soft
    path: paper/soft-fiber.png
    blend: multiply
    opacity: 0.18
    usage: [backgrounds]
  - id: glass-panel
    path: ui/glass-panel.png
    blend: normal
    opacity: 0.85
    usage: [callouts]
  - id: vignette-soft
    path: overlays/vignette.png
    blend: multiply
    opacity: 0.35
    usage: [global]
```

## Catégories obligatoires (pack minimal)

| ID | Rôle |
|----|------|
| `grain-subtle` | film grain léger (anti flat digital) |
| `paper-or-matte` | fond texturé |
| `gradient-brand` | atmosphère (pas violet générique IA) |
| `vignette-soft` | focus centre |
| `glass-or-panel` | callouts / tips |
| `noise-mask` | transitions / reveals |
| `dust-or-scratch` | option filmic (faible opacity) |

## Règles d’application Remotion

- Grain **global** opacity 0.08–0.16
- Max **2** overlays simultanés + 1 texture fond
- Textures ne doivent **jamais** réduire le contraste texte sous AA
- Préférer `mix-blend-mode` contrôlé ; tester en QA
- Pas de glow purple / glass spam

## Génération / sourcing

1. Si pack absent → créer `brand/textures/` depuis palette brand
2. Prompts texture : seamless, tileable, no text, 2048² min
3. Documenter blend + opacity dans le manifest (source de vérité)

## Handoff

Exporter liste `textures` dans `shotlist.yaml`  
→ `remotion-motion-short` consomme le manifest
