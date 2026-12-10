---
name: visual-qa-copy
description: >-
  QA visuelle, audio et correction texte pour shorts : orthographe, overflow,
  contraste, safe zones, sync captions, loudness VO/SFX, artefacts. Gate
  bloquante avant export/publish. Use when reviewing frames, fixing typos,
  visual QA, audio QA, checking safe zones, or validating a short before render.
---

# Visual QA + Copy Correction

**Gate bloquante.** Aucun « final » / publish sans `qa-report.md` = PASS.

## Processus

1. Extraire frames clés (hook, chaque beat, recap, CTA) + 1/s si doute
2. Checklist visuelle
3. Checklist texte (ON-SCREEN + captions + publish copy)
4. Corriger à la source (Remotion / captions / script) — pas de patch flou
5. Re-vérifier → écrire rapport

```bash
# extrait 1 frame / s
ffmpeg -i export/<slug>.mp4 -vf fps=1 projects/<slug>/qa/frames/f-%03d.png
```

## Checklist visuelle

- [ ] 1080×1920, 30fps, pas de letterbox involontaire
- [ ] Safe zone UI (haut TikTok/Reels, bas captions) libre — `refs/platform-specs.md`
- [ ] Pas de clipping texte / icônes
- [ ] Contraste texte ≥ AA approximatif (scrim si besoin)
- [ ] Alignements cohérents (marge L/R symétrique)
- [ ] Pas d’assets flous upscalés (pixel = nearest-neighbor)
- [ ] Perso cohérent avec `brand/character/refs/` (silhouette, teint, tenue)
- [ ] Plan = id catalogue world
- [ ] Textures : pas de bruit écrasant les pixels
- [ ] Pas de watermark / artefact IA (mains, texte fantôme)
- [ ] Transitions sans flash blanc violent
- [ ] Durée dans cible ; fin nette (pas de freeze mort)

## Checklist texte (FR)

- [ ] Orthographe + grammaire
- [ ] Accords / conjugaison
- [ ] Tutoiement **ou** vouvoiement constant
- [ ] Pas de double espace / typo apostrophe (`'` vs `'`)
- [ ] ON-SCREEN ≠ pavé : ≤ 8 mots idéalement
- [ ] Captions = VO (pas de divergence de sens)
- [ ] Titres publish sans CAPS lock abusif
- [ ] Chiffres / unités cohérents

## Checklist audio

- [ ] VO intelligible casque + haut-parleur téléphone
- [ ] Loudness ~ −14 LUFS ; pas de clipping
- [ ] SFX / mèmes ne masquent pas la VO
- [ ] Pas plus d’un meme/troll fort au même instant
- [ ] Musique bed clairement sous la VO
- [ ] Sync SFX ↔ cuts (±3 frames)

## Sévérité

| Niveau | Exemple | Action |
|--------|---------|--------|
| BLOCKER | Typo ON-SCREEN, overflow, safe zone cassée | Fix obligatoire |
| MAJOR | Contraste faible, sync ±5f+ | Fix avant publish |
| MINOR | Micro-alignement | Fix si temps |

PASS = 0 BLOCKER, 0 MAJOR.

## `qa-report.md`

```markdown
# QA — <slug>
Status: PASS | FAIL
Date: …

## Blockers
- …

## Majors
- …

## Minors
- …

## Text fixes applied
- …

## Frames reviewed
- qa/frames/…
```

## Handoff

PASS → render final + `publish-monetize`  
FAIL → boucle correction → re-QA
