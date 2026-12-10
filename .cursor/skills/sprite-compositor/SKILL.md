---
name: sprite-compositor
description: >-
  Compose et anime les sheets personnage + props fond noir + environnements
  lab (9:16 / 16:9) dans Remotion pour shorts pixel engineer. Use when
  animating character sprites, compositing props on lab backgrounds, slicing
  sprite sheets, or building motion from locked brand library assets.
---

# Sprite Compositor

Assemble une short à partir de la **library lockée** (`brand/library/inventory.yaml`) — pas de redesign.

## Calques (ordre Remotion)

1. **Environment** — `lab-vertical` (shorts) ou crop de `lab-horizontal` / `chalkboard-vertical`
2. **Prop hero** (optionnel) — PNG fond noir → `mix-blend` ou key near-black
3. **Character** — frame/pack depuis `animation-catalog.yaml`
4. **Kinetic type** + captions
5. Grain léger

## Choisir l’anim

Lire `brand/character/animation-catalog.yaml` → `beat_defaults`.

| Beat script | Pack |
|-------------|------|
| hook | `emotion_surprise` |
| erreur | `emotion_fail` |
| teach | `present` |
| demo | `repair_idle` |
| reveal | `emotion_eureka` |
| cta | `dance_viral` |

## Props sur fond noir

Fichiers `brand/world/props/**` et `vehicles/**` : fond `#000`.

- Afficher en AbsoluteFill avec scale ; ou supprimer le noir (threshold) si besoin
- Insert pédagogique : plan `PROP_insert` sans perso
- Démo : perso `repair_idle` + prop à côté / Ken Burns sur prop

## Formats

| Asset | Aspect | Usage |
|-------|--------|-------|
| `env-lab-vertical-9x16` | 9:16 | fond short défaut |
| `env-lab-horizontal-16x9` | 16:9 | long / crop centre → 9:16 |
| `env-chalkboard-vertical-9x16` | 9:16 | formules / recap |
| props / vehicle | carré 1:1 | overlay |

## Slice sheets (quand on découpe)

Pour animer vraiment frame-à-frame :

1. Noter grille visuelle de la sheet (hero gauche + grille droite)
2. Extraire frames dans `projects/<slug>/sprites/<pack>/f-XX.png`
3. Remotion : `Img` séquencé selon `fps_suggest` du pack

Tant que les frames ne sont pas découpées : utiliser le **hero crop** de la sheet + crossfade entre poses sheet (présent / émotion / dance hero).

## Shot recipe YAML

```yaml
shot: S02
env: lab-vertical
character_pack: present
character_frame: 2
prop: hub-motor
prop_scale: 0.45
plan_id: MS_gesture
```

## Handoff

→ `remotion-motion-short`  
→ QA : perso = refs lockées
