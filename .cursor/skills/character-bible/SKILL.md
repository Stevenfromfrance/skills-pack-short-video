---
name: character-bible
description: >-
  Verrouille le personnage principal pixel-art (apparence, outfit, poses,
  expressions, cadrages) pour reproduction exacte à chaque short. Use when
  generating the main character, matching reference sheets, locking poses, or
  keeping character consistency across episodes.
---

# Character Bible — reproduction exacte

Le perso est un **asset de marque**. Toute image doit matcher les refs user + `brand/character/character.yaml`. Zéro « variation créative » sur le design.

## Dossier (déposer tes visuels ici)

```
brand/character/
  character.yaml          # lock texte (identité)
  prompt_lock.txt         # bloc prompt à coller tel quel
  consistency-checklist.md
  refs/
    master/               # ⚠️ DROP tes visuels canoniques ici
    poses/                # poses validées
    outfits/              # variantes tenue si besoin
    expressions/          # visage
    props/                # outils tenus
    environments/         # perso dans le décor
  sheets/                 # turnaround / expression sheet générés après lock
```

**État actuel : `refs_locked: true`.**  
Master + poses + expressions + dance sheets sont dans `brand/character/`.  
Anims : `brand/character/animation-catalog.yaml`.  
Composer avec `sprite-compositor` avant de générer de nouvelles images.

## Identité (lockée sur refs user)

Nom de travail : **Ingénieure** (renommable dans `character.yaml`).

| Trait | Lock |
|-------|------|
| Style | Pixel art 8-bit, même monde que `pixel-engineer-world` |
| Genre / âge | Femme adulte |
| Morphologie | Silhouette marquée : poitrine généreuse, hanches/cuisses fortes, attitude confiante |
| Teint | Peau marron / métisse |
| Cheveux | Longs, attachés (queue / chignon de travail), style sexy soigné |
| Tenue | Scientifique × mécano : blouse/lab coat ouverte ou partielle + sous-couche technique, traces de graisse/huile, outils |
| Mood | Compétente, joueuse, pédagogue — pas caricature vulgaire hors brief |
| Interdit | Changer coiffure, teint, proportions, style non-pixel, autre outfit sans entrée `outfits/` |

Le texte ci-dessus est le **draft**. Dès que des refs sont dans `refs/master/`, elles **gagnent** sur ce tableau.

## Workflow « exact same style »

1. **Refs first** — ouvrir 1–3 images `refs/master/` + pose cible
2. Coller `prompt_lock.txt` + plan caméra (`camera-plans.yaml`)
3. Décrire **seulement** l’action / prop du beat (pas redesign)
4. Générer
5. Checklist `consistency-checklist.md` — FAIL = regénérer, ne pas « retoucher le design »
6. Si nouvel angle récurrent → l’ajouter dans `refs/poses/` (devient canon)

## Plans perso autorisés

Uniquement les ids de `brand/world/camera-plans.yaml` qui listent `uses_character: true`.  
Interdit d’inventer un gros plan / contre-plongée non catalogué.

## Seeds & reproductibilité

Dans chaque asset :

```yaml
character_id: ingeniere-01
plan_id: MS_workbench
ref_master: brand/character/refs/master/<file>
seed: <si le moteur le permet>
prompt_lock_version: v1
```

## Après réception des visuels user

Checklist agent :

- [ ] Copier fichiers dans `refs/master/` (noms stables `master-01.png`…)
- [ ] Noter traits observables dans `character.yaml`
- [ ] Réécrire `prompt_lock.txt` verbatim-friendly
- [ ] Marquer `refs_locked: true`
- [ ] Generer turnaround sheet → `sheets/turnaround.png` si manquant
- [ ] Confirmer à l’utilisateur : « style lock actif »

## Handoff

→ `pixel-engineer-world` pour décor/palette  
→ `asset-factory` pour production de masse
