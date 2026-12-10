# AGENTS — short pixel engineer

1. Suivre `short-video-pipeline`
2. **Library lockée** : `brand/library/inventory.yaml` — composer avant de générer
3. Perso : `character-bible` (`refs_locked: true`) + `animation-catalog.yaml`
4. Scènes : `sprite-compositor` (env lab 9:16/16:9 + props fond noir + sheets)
5. **Fond lab LOCK + desk sandwich** : BG `…/locked/bg-lab-empty-LOCKED.png` + FG desk `…/locked/fg_desk_LOCKED.png` — hero ENTRE les deux (pas sticker). Remaster : `tools/gemini/remaster_desk_sandwich.py` → `brand/character/refs/lab-v3/remastered/sandwich/`. Réf intégration : `brand/character/refs/lab-v3/refs/integration-perfect-solder.jpg`
6. Nouveaux assets seulement si manquants, avec `prompt_lock.txt`
7. VO `local-voiceover` ; SFX `sfx-meme-pack`
8. Livrables sous `projects/<slug>/`
