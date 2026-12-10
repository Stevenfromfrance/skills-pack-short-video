# Stack TTS locale (remplace ElevenLabs)

## Décision rapide

| Besoin | Moteur |
|--------|--------|
| FR qualité + clone | **Chatterbox Multilingual** (MIT) |
| Rapide / léger EN (FR ok limité) | **Kokoro-82M** (Apache-2.0) |
| Install zéro, FR immédiat | **edge-tts** (`fr-FR-DeniseNeural`) |
| Raspberry / ultra-light | **Piper** |

Chatterbox est le meilleur candidat open-weight « niveau ElevenLabs » (clone, expressivité). Kokoro brille en efficacité. edge-tts = filet de sécurité.

## Install suggérée (venv)

```bash
cd "/Users/savagesear/skills pack too make video"
python3 -m venv tools/tts/.venv
source tools/tts/.venv/bin/activate
pip install -U pip
pip install edge-tts pydub  # bootstrap toujours
# Chatterbox / Kokoro : suivre les README officiels du repo choisi
# et figer les versions dans tools/tts/requirements.txt
```

Documenter le repo exact + commit dans `tools/tts/README.md` après install.

## Profil voix série

`brand/voice/profile.yaml` = source de vérité.  
Une voix unique pour toute la série = branding auditif.

## Post-process obligatoire

1. Export WAV 48 kHz mono ou stéréo cohérent
2. `normalize_loudness.sh` → −14 LUFS
3. Trim silences
4. Écoute casque avant mix SFX

## Notes

- Resemble Chatterbox peut embarquer un watermark perceptuel (PerTh) — acceptable pour usage créateur
- Ne jamais committer de gros modèles dans git ; les mettre en cache local / `.gitignore`
- Pour monétisation YouTube : divulguer contenu synthétique si la plateforme l’exige
