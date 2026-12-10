---
name: asset-factory
description: >-
  Génère des assets shorts dans le style pixel-art 8-bit ingénieur (perso lock,
  plans caméra, prompts reproductibles, manifest). Use when generating assets,
  illustrations, character frames, props, or packing media for a Remotion short.
---

# Asset Factory (pixel engineer)

Tous les assets illustrés passent par **`pixel-engineer-world` + `character-bible`**. Pas de photoreal par défaut.

## Specs

| Type | Format | Notes |
|------|--------|-------|
| Frame perso / scène | PNG | 1080×1920 ou multiple entier de la grille pixel |
| Prop insert | PNG alpha | `PROP_insert` |
| Diagram pixel | PNG | pour `WS_diagram` |
| Thumb | PNG | même style, ≤ 4 mots |

Upscale : **nearest-neighbor** uniquement (jamais bicubic soft).

## Pipeline

1. Lire shotlist + `brand/world/camera-plans.yaml`
2. Vérifier `brand/character/character.yaml` (`refs_locked` ?) + `brand/library/inventory.yaml` (composer avant de générer)
3. Pour chaque shot : `plan_id` + action + prop
4. Prompt = `STYLE LOCK` (world) + `prompt_lock.txt` (character) + action
5. Générer via **Nano Banana 3** (`tools/gemini/banana3.sh`) si asset manquant
6. QA `consistency-checklist.md`
7. Écrire `assets/manifest.yaml`

## Nano Banana 3 (Gemini)

Modèle : `gemini-nano-banana-3` via Interactions API `v1beta`. Clé : `GEMINI_API_KEY` / `GOOGLE_API_KEY` dans `.env` (gitignored).

```bash
# Prop / insert RGBA (fond transparent)
./tools/gemini/banana3.sh generate \
  --prompt "HD pixel EV battery pack icon, crisp silhouette, no drop shadow" \
  --background transparent --aspect-ratio 1:1 --image-size 1K \
  --out projects/<slug>/assets/a-b1-prop-battery.png

# Perso cohérent (prompt_lock + master ref)
./tools/gemini/banana3.sh generate \
  --character-lock --character-ref \
  --prompt "Camera plan: MS_gesture. Action: points at battery gauge." \
  --background transparent --aspect-ratio 9:16 --image-size 2K \
  --out projects/<slug>/assets/a-hook-ms-gesture.png

# Edit alpha-preserving
./tools/gemini/banana3.sh edit \
  --image projects/<slug>/assets/a-b1-prop-battery.png \
  --prompt "Recolor casing to teal cyan accents; keep silhouette and transparency." \
  --background transparent --out projects/<slug>/assets/a-b1-prop-battery-v2.png
```

Meta écrit à côté : `*.png.meta.json` (`interaction_id` pour `--previous`).

## Prompt assembly

```
[contenu de brand — STYLE LOCK world]
[contenu de brand/character/prompt_lock.txt]
Camera plan: {plan_id} — {framing from camera-plans}.
Action/beat: {from script}.
Hero prop: {props-catalog id or none}.
Palette: engineer-8bit-v1 only.
Vertical 9:16, center safe zone.
Negative: [world negative list]
```

Si `refs_locked: true`, attacher / référencer `refs/master/*` dans l’outil image (img2img / reference) en priorité sur le texte.

## `assets/manifest.yaml`

```yaml
slug: ""
art_system: pixel-engineer-v1
assets:
  - id: a-hook-fail
    shot: S01
    kind: pixel_scene  # pixel_scene | pixel_prop | pixel_diagram | ui
    plan_id: MS_gesture
    character_id: ingeniere-01
    path: assets/a-hook-fail.png
    size: [1080, 1920]
    prompt: |
      ...
    ref_master: brand/character/refs/master/master-01.png
    seed: null
    source: ai|user
    consistency: pending  # pending | pass | fail
```

## Naming

```
a-<beat>-<plan_id_slug>.png
ex: a-hook-ms-gesture.png, a-b1-ws-diagram.png
```

## Gate

- [ ] Style 8-bit
- [ ] Perso = bible
- [ ] plan_id catalogue
- [ ] Illustre le beat
- [ ] Nearest-neighbor upscale

## Handoff

→ `texture-pack` (grain léger optionnel ; ne pas flouter les pixels)  
→ `remotion-motion-short`
