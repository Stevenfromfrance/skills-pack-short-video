DROP ZONE — assets générés dans Google AI Studio (Banana Pro web)

1. Dans AI Studio (web), génère avec Nano Banana 3 (ton abo Pro).
2. Export PNG/JPG ici.
3. Dans le repo :
     tools/gemini/.venv/bin/python tools/gemini/ingest_drop.py --kind scene --to-remotion
     tools/gemini/.venv/bin/python tools/gemini/ingest_drop.py --kind hero --to-remotion

Kinds: scene | hero | prop | sheet

API Cursor bloquée = clé Free Tier. L'abo Pro paye le WEB Studio, pas
automatiquement les appels API. Pour débloquer Cursor/CLI :
  https://aistudio.google.com → Billing → activer paid + claim crédits Pro ($10)
  puis coller la NOUVELLE clé paid dans .env (GEMINI_API_KEY)
