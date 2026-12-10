---
name: publish-monetize
description: >-
  Prépare publication automatisable et monétisation de shorts (TikTok, YouTube
  Shorts, Reels) : copy, hashtags, scheduling, CTA, funnels revenue. Use when
  posting content, writing descriptions, monetizing shorts, scheduling uploads,
  or packaging a release after QA PASS.
---

# Publish & Monetize

Uniquement **après** `visual-qa-copy` PASS. Produire le pack `projects/<slug>/publish/`.

## Pack `publish/`

```
copy.md           # titres, descriptions, hashtags par plateforme
schedule.yaml     # créneaux + statuts
monetization.md   # levier revenue de cette vidéo
licenses.md       # musiques / assets
thumb-notes.md    # quelle thumb utiliser
checklist-post.md
```

## Copy par plateforme

### YouTube Shorts
- Titre ≤ 100 car., promesse + mot-clé
- Description : 2 lignes savoir + CTA + hashtags (#Shorts)
- Pin comment : question / lien funnel

### TikTok
- Hook texte natif = 1ère ligne caption
- 3–5 hashtags ciblés (pas 30 génériques)
- CTA : save / duet / comment une question

### Instagram Reels
- Caption storytelling courte + CTA
- Cover frame = thumb lisible
- Alt text accessibilité

Template : sections dans `copy.md` séparées `## TikTok` / `## YouTube` / `## Reels`.

## `schedule.yaml`

```yaml
slug: ""
status: ready  # draft | ready | posted
posts:
  - platform: youtube_shorts
    datetime_local: ""
    file: export/<slug>.mp4
    status: pending
  - platform: tiktok
    datetime_local: ""
    file: export/<slug>.mp4
    status: pending
  - platform: reels
    datetime_local: ""
    file: export/<slug>.mp4
    status: pending
```

Automation : si API/outil connecté (Buffer, official APIs, scripts user), poster selon ce fichier. Sinon : checklist manuelle guidée — **ne jamais inventer de credentials**.

## Monétisation (par vidéo)

Chaque short doit servir **1 levier** explicite dans `monetization.md` :

| Levier | Quand |
|--------|--------|
| Attache funnel (lead magnet / newsletter) | Audience cold → liste |
| Soft sell offre | Contenu prouve le résultat |
| Affiliate outil montré | Démo honnête dans la short |
| Retarget / série | Cliffhanger → épisode suivant |
| Brand deal / sponsoring | Seulement si disclosure claire |
| YT Partner / fonds créateurs | Volume + retention (long jeu) |

Structure :

```markdown
## Objectif revenue de cette short
Levier: …
CTA mesurable: …
Asset funnel: (lien / code / épisode suivant)
KPI 7j: vues / saves / clics / opt-ins
Next content: …
```

## Checklist post

- [ ] QA PASS
- [ ] MP4 final + thumb
- [ ] Copy 3 plateformes
- [ ] Hashtags / geo / cover
- [ ] Lien / bio / pin prêts
- [ ] Disclosure si sponsoring
- [ ] `schedule.yaml` rempli
- [ ] Après post : URLs dans `schedule.yaml`

## Anti-patterns

- Publier sans CTA mesurable
- Spam hashtags
- Monetize avant clarté pédagogique (casse la confiance)
- Réutiliser la même caption partout sans adaptation
