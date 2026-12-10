---
name: pedagogical-script
description: >-
  Écrit des scripts de shorts pédagogiques (hook, beats, retention, CTA) et
  shot lists motion+image réelle. Use when writing scripts, hooks, voiceover
  copy, pedagogical structure, shotlist, or storyboarding a short.
---

# Pedagogical Script (Shorts)

Objectif : transmettre **un** savoir clairement, avec retention max 0–3s → fin.

## Structure obligatoire (15–60s)

| Beat | Timing | Rôle |
|------|--------|------|
| Hook | 0–3s | Promesse / douleur / surprise visuelle |
| Contexte | 3–8s | Pourquoi ça compte (1 phrase) |
| Enseignement | cœur | 2–5 beats concrets, 1 concept chacun |
| Preuve / démo | optionnel | Image réelle, UI, avant/après |
| Recap | 2–4s | 1 phrase mémorable |
| CTA | 2–3s | Action unique (save / follow / comment) |

Template : `templates/scripts/script-template.md`.

## Règles d’écriture

- **Une idée.** Si 2 idées → 2 shorts.
- Phrases **courtes** (max ~12 mots à l’oral).
- Verbes d’action ; pas de jargon non expliqué.
- Chaque beat a un **visuel pixel** : `plan_id` catalogue + action du perso / prop qui enseigne.
- Hook = bénéfice ou erreur courante, jamais « Salut les gars ».
- FR soigné : tutoiement ou vouvoiement **constant** (défaut : tu).

## Sortie `script.md`

```markdown
# <titre working>
Slug: <slug>
Durée cible: <s>s | Plateformes: …

## Hook (VO + ON-SCREEN)
VO: …
ON: …
VISUEL: …

## Beats
### B1 — <nom>
VO: …
ON: …
VISUEL: plan_id + action perso/prop — …

### B2 …
…

## Recap
…

## CTA
…

## Notes pédagogiques
- Concept à retenir:
- Erreur à éviter:
```

## Sortie `shotlist.yaml`

```yaml
fps: 30
width: 1080
height: 1920
shots:
  - id: S01
    beat: hook
    frames: [0, 90]
    type: pixel_scene  # pixel_scene | pixel_prop | pixel_diagram
    plan_id: MS_gesture  # from brand/world/camera-plans.yaml
    description: ""
    assets: [asset-ids]
    textures: [tex-ids]
    on_screen_text: ""
    motion: "kinetic-type | crt-flash | pointer"
```

## Formules de hook (choisir 1)

1. Erreur : « Tu fais X ? C’est pour ça que Y. »
2. Promesse : « En 30s, tu sauras faire X. »
3. Contraste : « Avant / après. »
4. Question : « Pourquoi X rate toujours ? »
5. Chiffre : « 1 règle qui change X. »

## Retention

- Changement visuel ≥ toutes les 2–3s
- ON-SCREEN = mots-clés, pas le paragraphe VO
- Cliffhanger micro entre beats (« et le piège… »)
- Jamais wall of text

## Handoff

→ `asset-factory` avec la shot list  
→ `audio-captions` avec le VO final
