# Spécifications de Correction : Mise en Scène, Profondeur, Animation et Compositing

Ce document détaille les corrections graphiques, d'animation, de mise en scène (staging) et de compositing à appliquer sur le rendu vidéo généré (probablement via Remotion, Canvas, FFmpeg ou moteur de rendu 2D).

## 1. Correction de la Mise en Scène & Gestion de la Profondeur (Z-Index / Masques)

Le personnage principal est actuellement posé "au-dessus" des décors comme un sticker, ce qui casse la perspective. Il doit être intégré **dans** l'environnement.

### A. Plan Atelier (Bureau / Établi au premier plan)

* **Problème actuel :** Le personnage flotte devant/sur l'établi, ses bottes chevauchent les outils et le bord de la table.

* **Correction attendue :**

  * Le personnage doit être positionné **derrière l'établi** (entre l'établi et le tableau noir du fond).

  * **Implémentation technique :** Séparer le background en deux calques (ou appliquer un masque de découpe / `clip-path`) :

    1. `layer_bg_back` : Mur, tableau noir, étagères, ordinateur à droite.

    2. `layer_character` : Le personnage (coupé au niveau de la taille/des hanches par le premier plan).

    3. `layer_bg_foreground_desk` : L'établi du bas avec la lampe, l'oscilloscope, le multimètre et les plans bleus, qui vient **recouvrir** le bas du corps du personnage.

  * Ajuster l'échelle (`scale`) et la position `Y` du personnage pour que ses coudes/mains arrivent naturellement juste au-dessus du plan de travail.

### B. Plan Tableau Noir (Gros plan / Plan moyen)

* **Problème actuel :** Le personnage est trop petit par rapport au tableau et semble flotter devant le rebord en bois (plinthe à craies).

* **Correction attendue :**

  * Le personnage doit être **debout devant le tableau**, à une échelle cohérente (plan américain ou plan taille : le bas du personnage doit être coupé par le bord inférieur de l'écran, ou ses pieds doivent reposer sur un sol cohérent, pas flotter devant le rebord à craies).

  * **Implémentation technique :** Augmenter le `scale` du personnage (environ `1.25x` à `1.4x` sur ce plan) et le décaler vers le bas (`translateY`) pour que le rebord en bois du tableau se situe derrière lui, au niveau de sa taille ou de ses cuisses.

## 2. Animation du Personnage (Rendre le Personnage Vivant)

* **Problème actuel :** Le personnage est complètement figé (image statique qui change uniquement d'une scène à l'autre), ce qui donne un rendu robotique et peu engageant.

* **Correction attendue :** Animer le personnage en continu pendant qu'il parle et explique les concepts :

  * **Synchronisation Labiale (Lip-Sync) :**

    * Animer la bouche en fonction de la piste audio (voix-off) ou de la cadence des sous-titres.

    * Utiliser un système de *visèmes* ou d'alternance d'états de bouche (`fermée`, `mi-ouverte`, `ouverte`, `arrondie`) piloté par l'amplitude audio (volume) en temps réel, avec retour à la bouche fermée pendant les pauses.

  * **Gestuelle des Bras et des Mains :**

    * Ajouter des mouvements naturels des mains et avant-bras (ex: pointer vers l'encart `SPEC VIEW` ou le tableau noir lors des explications, lever la main pour appuyer un point important, alterner entre posture de réflexion et posture explicative).

    * Utiliser des transitions fluides (*easing*) ou un système de rigging 2D / *sprite sheets* animés.

  * **Micro-animations de Vie (Idle Animations) :**

    * **Clignement des yeux :** Ajouter un clignement naturel toutes les 3 à 5 secondes (fermeture rapide sur 3-4 frames).

    * **Respiration & Balancement :** Ajouter un léger mouvement de respiration au niveau du buste/épaules (`translateY` subtil de `2px` à `4px` sur une courbe sinusoïdale lente) et de légers hochements de tête pour accompagner l'intonation de la voix.

## 3. Amélioration du Détourage des Assets (Keying & Alpha Masking)

* **Problème actuel :** Certains assets (notamment le personnage et certains composants dans l'encart "SPEC VIEW" comme le moteur moyeu ou les câbles) présentent des artefacts de détourage :

  * Franges/halos de pixels résiduels autour des contours (surtout au niveau des cheveux, des lunettes et des bottes).

  * Zones semi-transparentes involontaires ou intérieur des boucles mal vidé.

* **Correction attendue :**

  * **Si utilisation de fonds verts/unis (Chroma Key) :** Resserrer les seuils de tolérance (`similarity` / `blend`) et appliquer un léger *spill suppression* + contraction du masque (`erode` de `1px`) suivi d'un adoucissement très léger (`feather` de `0.5px`).

  * **Si utilisation d'assets PNG/WebP pré-détourés :** Vérifier que les assets sont exportés avec un canal Alpha propre (sans anti-aliasing sur fond blanc/gris). Forcer un pré-traitement des sprites avec un seuil alpha strict (`alpha > 0.8 ? 1 : 0` pour garder le rendu *pixel-art / cel-shaded* bien net sans bords flous).

## 4. Autres Problèmes Visuels Détectés à Corriger

En analysant l'ensemble de la séquence, voici les autres bugs graphiques repérés :

### A. Artefact de Texte Corrompu sur le Tableau Noir (CRITIQUE)

* **Observation :** Sur **tous les plans** (Atelier ET Gros plan Tableau), un texte blanc coupé/glitché apparaît en haut à gauche du tableau noir (ressemble au haut des lettres `"3D VOXEL IN..."` ou similaire, coupé horizontalement).

* **Action :** Identifier ce calque texte fantôme dans le composant du tableau noir ou dans le background et le supprimer complètement.

### B. Chevauchement des Titres Centraux avec le Personnage

* **Observation :** Les gros titres blancs/oranges au centre de l'écran (`KNOW YOUR SPECS`, `EVERY PART HAS A LIMIT`, `V · A · Ah`, `BMS = BODYGUARD`, `IBAT vs IPHASE`, `WEAKEST LINK WINS`) passent **par-dessus** le bras, la main ou le visage du personnage (très visible à `00:36` avec `BMS = BODYGUARD` sur son ventre/bras, et à `01:43` avec `WEAKEST LINK WINS` sur son bras levé).

* **Action :**

  * Décaler la zone de sécurité des titres vers la droite (alignement à droite ou centré sur les 60% droits de l'écran) lorsque le personnage est à gauche.

  * Ou placer les titres dans un encart UI dédié (ex: sous la fenêtre `SPEC VIEW` en haut à droite) pour garantir une lisibilité parfaite sans jamais masquer le personnage.

### C. Alignement des Fenêtres "SPEC VIEW"

* **Observation :** À `01:43` (plan final), l'encart `SPEC VIEW` disparaît, mais le sous-titre `EB.02 — Tune under your ceilings` apparaît au milieu de l'écran juste sous le titre principal, ce qui surcharge le centre de l'image.

* **Action :** Intégrer `EB.02 — Tune under your ceilings` dans un bandeau propre en haut de l'écran (header) ou juste au-dessus des sous-titres du bas, avec un fond semi-transparent pour le détacher du décor.

### D. Cohérence de l'Éclairage et des Ombres (Contact Shadows)

* **Observation :** Le personnage n'a aucune ombre portée sur le tableau noir (sur le plan tableau) ni d'ombre ambiante derrière l'établi.

* **Action :** Ajouter un filtre `drop-shadow` subtil (ex: `drop-shadow(8px 12px 0px rgba(0, 0, 0, 0.35))` pour respecter le style illustration/pixel) sur le calque du personnage lorsqu'il est devant le tableau noir afin de l'ancrer dans le décor.

## 5. Checklist d'Implémentation pour l'IA (Cursor)

* \[ \] Découper le background de l'atelier en 2 plans (Arrière-plan + Établi premier plan) et insérer le personnage entre les deux (`z-index`).

* \[ \] Ajuster le `scale` et la position `Y` du personnage sur la scène "Tableau noir" pour qu'il soit debout devant le tableau à une échelle réaliste.

* \[ \] Implémenter l'animation de la bouche (*lip-sync* basé sur l'audio/voix-off).

* \[ \] Animer les mains/bras (gestuelle explicative) ainsi que les micro-mouvements (*idle* : clignement des yeux, respiration, hochements de tête).

* \[ \] Supprimer le texte blanc coupé/buggé incrusté sur le tableau noir (`"3D VOXEL..."`).

* \[ \] Nettoyer le détourage des sprites (contraction alpha `1px` ou nettoyage des PNG) pour éliminer les halos sur les contours.

* \[ \] Repositionner les titres centraux (`KNOW YOUR SPECS`, `BMS = BODYGUARD`, etc.) pour éviter toute collision avec le personnage.

* \[ \] Ajouter une ombre portée stylisée (`drop-shadow`) derrière le personnage sur le plan tableau.