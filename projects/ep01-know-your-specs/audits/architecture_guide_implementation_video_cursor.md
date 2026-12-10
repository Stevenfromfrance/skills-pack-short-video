# Guide d'Architecture & Spécifications Techniques — Animation & Compositing Vidéo

Ce document sert de **contexte maître pour Cursor**. Il définit l'architecture des calques, la pile d'outils (stack) à installer/utiliser, la pipeline de génération/détourage des assets et la logique d'animation du personnage pour éliminer l'effet "sticker superposé" et rendre la scène vivante.

---

## 1. Vue d'Ensemble & Objectifs du Projet

* **Format :** Vidéo verticale éducative (`1080x1920`, `9:16`, `30fps` ou `60fps`) de style pixel-art / illustration technique.
* **Problème principal à résoudre :** Le personnage est actuellement collé par-dessus l'image de fond (il flotte devant l'établi) et reste statique (changements de poses brusques sans transitions, bouche immobile).
* **Objectif cible :**
  1. **Intégration spatiale (Profondeur) :** Placer le personnage **derrière l'établi** dans le plan laboratoire (l'établi masque naturellement le bas de son corps) et **debout bien ancré devant le tableau** dans le plan gros plan.
  2. **Animation continue (Vie) :** Animer le personnage en temps réel (lip-sync calé sur la voix off, respiration, clignement des yeux, gestuelle fluide des bras/mains).
  3. **Détourage & Compositing propres :** Éliminer les halos/artefacts autour des assets et harmoniser les ombres et l'éclairage.

---

## 2. Stack Technique & Outils que Cursor Doit Utiliser

Cursor doit s'appuyer sur les outils et bibliothèques suivants pour automatiser le pipeline :

1. **Moteur de rendu vidéo :** **Remotion** (`@remotion/cli`, `remotion`, `@remotion/media-utils`) — permet de composer les calques React/CSS/Canvas image par image avec une précision parfaite.
2. **Synchronisation Labiale Automatique (Lip-Sync) :** **Rhubarb Lip Sync** (CLI externe) — analyse la piste audio de la voix off (`.wav`/`.mp3`) et génère un fichier `lipsync.json` contenant les timestamps exacts des phonèmes (`A`, `B`, `C`, `D`, `E`, `F`, `G`, `H`, `X`).
3. **Traitement d'images & Détourage :**
   * **`sharp`** (Node.js) ou **Python (`rembg` / `Pillow` / `OpenCV`)** : pour découper les décors en calques, nettoyer les canaux alpha (suppression des halos blancs/gris) et redimensionner les sprites en mode *nearest-neighbor* (pour préserver la netteté pixel-art).
4. **Animations fluides :** API native `interpolate()` et `spring()` de Remotion (éviter les changements d'état secs sans transition).

---

## 3. Architecture des Assets & Découpage des Calques (`Z-Index`)

Ne plus utiliser une image de fond unique (`background.png`). Le projet doit être structuré en **4 plans distincts** :

### A. Plan Laboratoire (`SceneLab`)
* `z-index: 1` — **`bg_lab_back.png`** : Mur en briques, tableau vert du fond, étagères à outils, ordinateur à droite, sol. *(La table du premier plan doit être retirée de ce calque ou masquée).*
* `z-index: 2` — **`CharacterRig` (Personnage animé)** : Positionné debout entre le mur du fond et la table. Le bas de son corps (hanches/jambes) descend derrière la table. Inclut une ombre portée (`drop-shadow`) projetée vers l'arrière.
* `z-index: 3` — **`fg_lab_desk.png` (Premier plan)** : L'établi du bas détouré en PNG transparent (lampe articulée, oscilloscope, multimètre, fer à souder, plans bleus). Ce calque passe **par-dessus** le bas du personnage pour créer l'occlusion physique.
* `z-index: 4` — **`UIOverlay`** : Fenêtre `SPEC VIEW` en haut à droite, titres de section et sous-titres.

### B. Plan Tableau Noir (`SceneBlackboard`)
* `z-index: 1` — **`bg_blackboard.png`** : Mur en briques et grand tableau vert propre (sans texte buggé).
* `z-index: 2` — **`CharacterRig` (Personnage animé)** : Agrandi (`scale: 1.3`) et ancré sur le bord inférieur de l'écran (cadrage plan américain / taille) de sorte que le rebord en bois à craies du tableau passe **derrière** sa taille. Ajouter une ombre portée douce sur le tableau vert (`drop-shadow(10px 10px 4px rgba(0,0,0,0.4))`).
* `z-index: 3` — **`UIOverlay`** : Textes explicatifs alignés sur la partie droite du tableau (jamais sur le personnage).

---

## 4. Structure Modulaire du Personnage (`CharacterRig`)

Pour rendre le personnage vivant sans avoir à dessiner des centaines d'images, découper le sprite du personnage en **sous-calques articulés** dans `public/assets/character/` :

```text
public/assets/character/
├── torso_base.png        # Buste, blouse blanche, ceinture à outils (point de pivot : bassin)
├── head_base.png         # Tête, cheveux, lunettes sur le front (point de pivot : cou)
├── eyes_open.png         # Yeux ouverts (regard vers la caméra ou vers le tableau)
├── eyes_closed.png       # Paupières fermées (pour le clignement)
├── mouth_A.png           # Bouche fermée (repos / M, B, P)
├── mouth_B.png           # Bouche légèrement ouverte (consonnes / E, I)
├── mouth_C.png           # Bouche ouverte (A)
├── mouth_D.png           # Bouche grande ouverte (AA)
├── mouth_E.png           # Bouche arrondie (O)
├── mouth_F.png           # Bouche pincée (U, W, OO)
├── arm_left_idle.png     # Bras gauche au repos / sur la hanche
├── arm_left_point.png    # Bras gauche pointant vers le tableau ou SPEC VIEW
├── arm_right_chin.png    # Bras droit main au menton (réflexion)
└── arm_right_gesture.png # Bras droit ouvert (explication)
```

### Règles d'Animation Procédurale (à coder dans `CharacterRig.tsx`)
1. **Respiration (Idle Breathing) :** Appliquer sur `torso_base` et `head_base` une oscillation sinusoïdale continue :
   * `translateY = Math.sin(frame / 15) * 3` (mouvement vertical subtil de `3px`).
   * `rotate = Math.sin(frame / 25) * 0.8` (micro-balancement en degrés).
2. **Clignement des yeux (Blink) :** Toutes les `110` frames (~3.6s), afficher `eyes_closed.png` pendant `4` frames.
3. **Lip-Sync (Bouche) :** Lire le fichier `lipsync.json` généré par Rhubarb et afficher le sprite `mouth_*.png` correspondant au phonème actif à la frame `t`. Revenir à `mouth_A.png` dès que le volume audio est nul.
4. **Gestuelle des bras :** Synchroniser le changement de pose des bras (`arm_left_*`, `arm_right_*`) avec les marqueurs de phrases du script audio, en ajoutant un léger amorti (`spring`) lors de chaque changement de geste.

---

## 5. Corrections Graphiques & Détourage des Assets

Cursor doit appliquer les correctifs suivants sur les fichiers existants :

1. **Nettoyage du détourage (Alpha Matting / Pixel-Art Crispness) :**
   * Utiliser un script `sharp` pour supprimer les pixels semi-transparents résiduels autour du personnage et des composants techniques (`battery`, `anderson`, `controller`, `hub_motor`) en appliquant un seuil alpha (`alpha < 180 -> 0`, `alpha >= 180 -> 255`) et une érosion de `1px` si un halo blanc persiste.
   * Forcer `imageRendering: 'pixelated'` en CSS sur tous les sprites pixel-art pour éviter le flou de mise à l'échelle.
2. **Intégration des composants dans `SPEC VIEW` :**
   * S'assurer que les objets (câbles, connecteurs Anderson, moteur, contrôleur) ont un fond 100 % transparent et s'affichent proprement sur la grille sombre de `SPEC VIEW`, avec une légère animation d'apparition (`scale` de `0.9` à `1` + `opacity`).
3. **Correction des textes et collisions :**
   * **Supprimer** l'artefact de texte blanc coupé en haut à gauche du tableau noir.
   * **Décaler** les titres centraux (`KNOW YOUR SPECS`, `BMS = BODYGUARD`, `IBAT vs IPHASE`, `WEAKEST LINK WINS`) dans une zone dédiée à droite (`left: 42%`, `width: 53%`) pour qu'ils ne chevauchent jamais le personnage.

---

## 6. Plan d'Action Étape par Étape pour Cursor

* [ ] **Étape 1 (Scripts Assets) :** Créer un script Node.js (`scripts/process-assets.js` avec `sharp`) pour nettoyer les contours alpha des sprites et séparer `fg_lab_desk.png` du fond du laboratoire.
* [ ] **Étape 2 (Pipeline Audio / Lip-Sync) :** Intégrer ou exécuter Rhubarb Lip Sync sur la voix off pour générer `src/data/lipsync.json`.
* [ ] **Étape 3 (Composant Personnage) :** Créer `src/components/CharacterRig.tsx` assemblant le corps, la tête, les yeux clignotants, la bouche pilotée par `lipsync.json` et les bras articulés avec respiration sinusoïdale.
* [ ] **Étape 4 (Composition des Scènes) :** Mettre à jour `SceneLab.tsx` (sandwich `bg_lab_back` -> `CharacterRig` -> `fg_lab_desk` -> `UI`) et `SceneBlackboard.tsx` (personnage agrandi + ombre portée + textes décalés à droite).
* [ ] **Étape 5 (Vérification visuelle) :** Générer des frames de prévisualisation (`npx remotion still`) aux timestamps clés (`00:02`, `00:10`, `00:38`, `01:08`, `01:45`) pour valider l'occlusion derrière la table et la position des textes.