---
name: local-voiceover
description: >-
  Génère une voiceover haute qualité en local sans ElevenLabs (Chatterbox
  Multilingual, Kokoro, Piper, edge-tts), clone de voix, normalisation LUFS.
  Use when replacing ElevenLabs, generating TTS, local voiceover, voice clone,
  or autonomous narration for shorts.
---

# Local Voiceover (sans ElevenLabs)

Objectif : VO **autonome**, offline-capable, qualité pro pour shorts pédagogiques FR.

## Choix du moteur (ordre recommandé)

| Priorité | Moteur | Quand | Licence |
|----------|--------|-------|---------|
| **1** | **Chatterbox Multilingual** | Qualité max + FR + clone ~5–10s | MIT |
| 2 | **Kokoro-82M** | Rapide CPU/GPU, narration propre (FR limité) | Apache-2.0 |
| 3 | **edge-tts** | Zéro GPU, bootstrap immédiat FR | Usage Microsoft Edge |
| 4 | **Piper** | Edge / Pi / très léger (moins naturel) | vérifier fork |

**Défaut série FR** : Chatterbox Multilingual.  
**Fallback immédiat** : `edge-tts` si le modèle local n’est pas installé.  
Ne pas proposer ElevenLabs sauf demande explicite.

Repos : `refs/tts-stack.md`.

## Fichiers projet

```
brand/voice/
  profile.yaml          # moteur, voix, clone ref
  clone-ref.wav         # 5–15s, propre, une seule voix
projects/<slug>/audio/
  vo-raw.wav
  vo.wav                # normalisé
  vo-meta.yaml          # moteur, seed, texte, durée
```

## `brand/voice/profile.yaml`

```yaml
engine: chatterbox-multilingual  # chatterbox-multilingual | kokoro | edge-tts | piper
language: fr
speaking_rate: 1.0
style: pedagogique-direct  # clair, pas radio drama
clone_ref: brand/voice/clone-ref.wav  # optionnel
edge_voice: fr-FR-DeniseNeural       # si edge-tts
kokoro_voice: ""                     # si kokoro
loudness_lufs: -14
peak_db: -1.5
```

## Workflow

1. Lire VO depuis `script.md` (lignes `VO:`) → `projects/<slug>/audio/vo-script.txt`
2. Phrases courtes ; ponctuation orale (virgules = respirations)
3. Générer `vo-raw.wav` avec le moteur du profile
4. Normaliser → `vo.wav` (script `scripts/normalize_loudness.sh`)
5. Écrire `vo-meta.yaml` + timestamps pour captions
6. QA audio (ci-dessous) avant mix SFX

## Commandes de référence

### edge-tts (bootstrap FR)

```bash
pip install edge-tts
edge-tts --voice fr-FR-DeniseNeural \
  --file projects/<slug>/audio/vo-script.txt \
  --write-media projects/<slug>/audio/vo-raw.mp3
ffmpeg -y -i projects/<slug>/audio/vo-raw.mp3 projects/<slug>/audio/vo-raw.wav
```

Voix FR utiles : `fr-FR-DeniseNeural`, `fr-FR-HenriNeural`, `fr-FR-EloiseNeural`.

### Normalisation

```bash
bash .cursor/skills/local-voiceover/scripts/normalize_loudness.sh \
  projects/<slug>/audio/vo-raw.wav \
  projects/<slug>/audio/vo.wav
```

### Chatterbox / Kokoro

Suivre `refs/tts-stack.md` (install + invoke). Preferer un venv projet `tools/tts/`.

## Qualité VO (gate)

- [ ] Pas de robotisme excessif / artefacts
- [ ] Prononciation FR OK (sigles épelés dans le script si besoin : « API » → « A.P.I. »)
- [ ] Rythme pédagogique (ni trop lent, ni rush)
- [ ] Silences > 0.45s coupés sauf respiration utile
- [ ] Loudness ~ −14 LUFS, peak < −1.5 dB
- [ ] Pas de musique dans le fichier VO

## Clone de voix (éthique)

- Uniquement voix **dont l’utilisateur a les droits** (sa voix ou licence claire)
- Ref 5–15s, pièce calme, une phrase neutre
- Jamais cloner une célébrité / tiers sans droit

## Handoff

→ `sfx-meme-pack` (cues)  
→ `audio-captions` (captions sync sur `vo.wav`)
