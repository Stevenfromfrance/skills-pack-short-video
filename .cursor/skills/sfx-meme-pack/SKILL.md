---
name: sfx-meme-pack
description: >-
  Enrichit les shorts avec packs SFX (whoosh, UI, punch), mèmes sonores et
  troll sounds synchronisés au motion/Remotion. Use when adding meme sounds,
  troll SFX, sound design packs, whooshes, punchlines audio, or comic timing
  to educational shorts.
---

# SFX / Meme / Troll Pack

Les sons « troll » et mèmes **ponctuent** la pédagogie : erreur → sting, vérité → ding, transition → whoosh. Jamais un mur de bruit.

## Structure packs

```
brand/sfx/
  manifest.yaml
  whoosh/          # sweeps, reverses
  ui/              # clicks, toggles, notifications
  punch/           # impacts, bass drops courts
  transition/      # risers, cuts
  meme/            # mèmes « pédagogiques » réutilisables
  troll/           # fails, bruh, record scratch, wilhelm-lite…
  ambient/         # beds très bas (optionnel)
```

Épisode :

```
projects/<slug>/audio/sfx/     # copies ou symlinks utilisés
projects/<slug>/audio/cues.yaml
```

## `brand/sfx/manifest.yaml`

Chaque son a un **rôle dramatique** :

```yaml
pack_id: sfx-core-v1
items:
  - id: whoosh-soft
    path: whoosh/soft-01.wav
    category: whoosh
    mood: clean
    max_db: -12
    tags: [transition]
  - id: ui-ding
    path: ui/ding-correct.wav
    category: ui
    mood: success
    max_db: -10
    tags: [recap, correct]
  - id: troll-record-scratch
    path: troll/record-scratch.wav
    category: troll
    mood: fail
    max_db: -8
    tags: [erreur, hook]
  - id: meme-vine-boom
    path: meme/vine-boom.wav
    category: meme
    mood: punch
    max_db: -9
    tags: [reveal, punchline]
    note: "1× max par short"
```

## Catégories & dosages

| Catégorie | Usage | Dosage |
|-----------|--------|--------|
| `whoosh` | Changements de beat | presque chaque cut |
| `ui` | Checklists, correct/incorrect | sur points pédagogiques |
| `punch` | Reveal / chiffre clé | 1–3× |
| `meme` | Punchline mémorable | **max 1–2×** / short |
| `troll` | Sur **l’erreur** à éviter | 1× idéal (hook ou anti-exemple) |
| `ambient` | Bed texture | très bas ou off |

Règle d’or : **VO > SFX > musique**.  
SFX peak typique : −8 à −14 dB sous le peak VO.  
Musique bed : −18 à −22 dB sous VO.

## `cues.yaml` (sync Remotion / FFmpeg)

```yaml
fps: 30
cues:
  - id: c1
    sfx: troll-record-scratch
    start_frame: 12
    gain_db: -4
    reason: "marque l'erreur du hook"
  - id: c2
    sfx: whoosh-soft
    start_frame: 90
    gain_db: -8
    reason: "entrée beat B1"
  - id: c3
    sfx: ui-ding
    start_frame: 420
    gain_db: -6
    reason: "recap validé"
  - id: c4
    sfx: meme-vine-boom
    start_frame: 480
    gain_db: -5
    reason: "punchline unique"
```

Template : `templates/audio/cues-template.yaml`.

## Mapping pédagogique (enrichit énormément)

| Moment script | SFX typique |
|---------------|-------------|
| Hook erreur | `troll-record-scratch` / `troll-bruh` |
| « Ne fais pas ça » | `troll-fail-buzzer` |
| Étape correcte | `ui-ding` / `ui-check` |
| Transition beat | `whoosh-soft` / `whoosh-fast` |
| Chiffre / reveal | `punch-impact` / `meme-vine-boom` |
| CTA | `ui-pop` léger |

## Ton série

- Pédagogique **premium** : whoosh + ui + 1 punch ; troll rare et subtil
- Pédagogique **internet / mème** : troll + meme OK si ça sert la retention
- Jamais superposer 3 SFX sur la même frame
- Éviter mèmes copyright-douteux en monétisation strict → préférer packs libres (voir licences)

## Sourcing packs

Priorité :

1. Sons déjà dans `brand/sfx/` (owner)
2. Freesound / Pixabay / Mixkit — **licence commerciale** notée
3. Génération synthétique courte (whoosh) via tools si besoin

Chaque ajout → entrée manifest + ligne dans `publish/licenses.md`.

Scripts utilitaires : `scripts/list_pack.sh`, `scripts/mix_cues_preview.sh`.

## Intégration Remotion

- Soit `<Sequence>` + `<Audio src={staticFile(...)} />` à `start_frame`
- Soit pré-mix FFmpeg → un seul `mix.wav` (plus simple publish)

Pré-mix (après VO) :

```bash
bash .cursor/skills/sfx-meme-pack/scripts/mix_cues_preview.sh \
  projects/<slug>/audio/vo.wav \
  projects/<slug>/audio/cues.yaml \
  projects/<slug>/audio/mix.wav
```

## Handoff

→ `audio-captions` (captions sur timeline finale)  
→ `visual-qa-copy` (+ écoute : pas de clipping SFX)
