# 📋 Audit Vidéo & Directives Techniques (Pour Agent Cursor)

Ce document recense l'ensemble des défauts audio, visuels, d'intégration et de rythme identifiés dans la vidéo générée, ainsi que les directives exactes à appliquer dans le code/pipeline de génération pour obtenir un rendu professionnel.

---

## 1. 🎙️ Audio & Synthèse Vocale (TTS)

### Problèmes identifiés :
* **Rendu robotique "bas de gamme" :** La voix manque d'intonation naturelle, de respiration et de variation émotionnelle (prosodie très plate, typique des anciens modèles TTS ou mal configurés).
* **Bugs de répétition (Looping / Glitch TTS) :** 
  * À `00:33` : *"how long it lasts... tank, how long it lasts"* (répétition du mot "tank" et de la phrase).
  * À `01:20` : *"450 on the battery side, 450 on the battery side, 450 on the phases"* (triple bégaiement sur la valeur et mauvais terme répété).
* **Prononciation hachée des acronymes :** "B.M.S." et "R.P.M." sont épelés de façon rigide.
* **Absence d'habillage sonore :** Aucun *sound design* (bruits d'interface, *whoosh* lors des transitions d'assets, ambiance légère d'atelier) ni musique de fond lo-fi/tech à faible volume pour lier le tout.

### Directives pour Cursor :
1. **Changer de moteur/modèle TTS :** Passer sur un modèle haute fidélité (ex: *ElevenLabs Multilingual v2 / Turbo v2.5*, *OpenAI TTS-1-HD* avec voix `nova` ou `shimmer`, ou *Cartesia Sonic*) avec un réglage de *stability* autour de `0.45 - 0.55` pour plus d'expressivité.
2. **Nettoyer le script avant synthèse :** Supprimer les points entre les acronymes (`BMS` au lieu de `B.M.S.` si le modèle le lit naturellement, ou utiliser des balises SSML `<break time="0.2s"/>`) et vérifier l'absence de doublons dans les chunks de texte envoyés à l'API.
3. **Ajouter une piste audio de fond :** Intégrer une musique de fond instrumentale douce (ducking à `-24dB` / `-28dB` sous la voix) + des bruitages légers (*pop/whoosh*) à l'apparition de chaque composant.

---

## 2. 🎨 Direction Artistique, Perspectives & Assets

### Problèmes identifiés :
* **Rupture totale de style (Clash visuel) :** 
  * L'arrière-plan et le personnage sont en **Pixel Art / 2D illustré** avec contours noirs marqués et ombrage plat.
  * Les objets superposés (scooter à `00:00`, connecteur Anderson à `00:59`, contrôleur FarDriver à `01:06`, moteur à `01:37`) sont des **renders 3D photoréalistes ou photos détourées**. Cela donne un effet "copier-coller Paint" très amateur.
* **Problèmes d'échelle, de perspective et d'ancrage :**
  * Le personnage tend la main (`00:00`, `00:52`, `01:06`, `01:30`), mais les objets flottent arbitrairement devant lui, parfois en lui cachant le visage (`01:06` : le contrôleur masque complètement la tête du personnage !).
  * Les câbles (`00:17`, `00:52`) sont des formes géométriques basiques dessinées par-dessus sans aucune ombre portée ni interaction réaliste avec les mains.
  * À `01:35`, le moteur moyeu (hub motor) est remplacé brusquement par un gros moteur central industriel (`01:37`) qui ne correspond pas au sujet ("hub motor").
* **Artefact de texte corrompu en arrière-plan :** Au-dessus de la tête du personnage (sur le tableau vert et le mur), un texte blanc glitché (`"3D VOXEL IN..."` coupé) apparaît de manière permanente sur toutes les scènes.

### Directives pour Cursor :
1. **Unifier le style des assets :**
   * *Option A (Recommandée) :* Générer tous les composants (batterie, BMS, câble 6 AWG, connecteur Anderson, contrôleur, moteur moyeu) dans le **même style Pixel Art / Illustration 2D** que le décor (via un prompt cohérent ou un filtre de post-traitement / *pixelation + outline* appliqué aux assets).
   * *Option B :* Si des visuels réalistes/schémas techniques sont utilisés, les afficher dans un **encart dédié (fenêtre HUD / écran holographique / cadre tableau)** à droite du personnage, jamais posés à cru sur le personnage.
2. **Corriger le positionnement (Safe Zones / Bounding Boxes) :**
   * Définir une zone stricte pour les assets (ex: moitié droite de l'écran `x: 55% à 90%`, `y: 25% à 60%`) afin de **ne jamais superposer un objet sur le visage ou le buste du personnage** (qui doit rester ancré à gauche `x: 10% à 45%`).
3. **Nettoyer le fond (Background) :** Régénérer ou inpaint le décor du laboratoire et la scène du tableau noir pour supprimer l'artefact de texte blanc coupé en haut au centre.
4. **Cohérence technique des visuels :** Utiliser uniquement un visuel de **moteur-roue (Hub Motor)** lorsque le script parle de *hub motor*.

---

## 3. 📝 Typographie, Sous-titres & Mise en page (UI/UX)

### Problèmes identifiés :
* **Superposition et collision de textes :**
  * À `00:36` : Le mot `"BMS"` apparaît en gris semi-transparent juste derrière le bandeau `"BMS = BODYGUARD"`.
  * À `01:12` : Le titre `"IBAT vs IPHASE"` est recouvert par le bas du contrôleur 3D, le rendant illisible.
  * À `01:47` : Le texte `"Ep. 02 — Tune under your ceilings"` est masqué par le titre orange `"WEAKEST LINK WINS"`.
* **Manque de dynamisme des sous-titres :** Les sous-titres sont dans un rectangle gris opaque statique très basique, sans mise en valeur des mots-clés (pas de highlight mot à mot).
* **Animations quasi inexistantes :** Le personnage alterne uniquement entre 3 poses fixes sans mouvement de bouche (*lip-sync*), sans clignement des yeux, et les images apparaissent par simple *cut* sec.

### Directives pour Cursor :
1. **Hiérarchie Z-Index & Layout strict :**
   * Séparer clairement les calques : `Fond (z-0)` -> `Personnage (z-1)` -> `Assets (z-2)` -> `Titres de section (z-3)` -> `Sous-titres (z-4)`.
   * Garantir une marge verticale stricte entre le titre de chapitre (ex: `y: 68%`) et la boîte de sous-titres (ex: `y: 78%`) pour éviter tout chevauchement.
2. **Moderniser les sous-titres :** Remplacer le bloc gris statique par des sous-titres dynamiques style *Shorts/Reels* (police sans-serif grasse type *Montserrat/Inter*, contour noir épais ou ombre portée, mise en évidence en couleur jaune/orange du mot actif).
3. **Ajouter du mouvement (Motion Design) :**
   * Appliquer un léger zoom continu (*Ken Burns effect* subtil) ou un mouvement de caméra respirant sur le décor.
   * Animer l'entrée/sortie des composants (slide + fade + léger rebond `spring`) accompagnés d'une ombre portée douce.

---

## 🤖 Prompt prêt à copier-coller dans Cursor

> **Copie et colle le bloc ci-dessous dans le chat de Cursor :**

```text
Analyse le fichier audit_video_ebike_cursor.md que je viens d'ajouter au projet. 
Nous devons corriger 4 problèmes majeurs dans notre pipeline de génération vidéo :

1. AUDIO / TTS : Remplace la voix actuelle par un modèle TTS beaucoup plus naturel et expressif, corrige les bugs de répétition dans le script (ex: "how long it lasts", "450 on the battery side"), et ajoute une musique de fond légère + des SFX sur les transitions d'assets.
2. COHÉRENCE VISUELLE & PERSPECTIVE : Supprime les renders 3D/photos bruts posés par-dessus le pixel art. Soit nous générons les assets dans le même style pixel art / 2D illustré, soit nous les intégrons proprement dans un cadre/écran HUD sur la partie droite de l'écran. Ne superpose JAMAIS un asset sur le visage du personnage.
3. NETTOYAGE DU DÉCOR : Supprime le texte blanc glitché ("3D VOXEL...") en haut des images de fond.
4. UI / SOUS-TITRES : Corrige les collisions de calques (ex: le titre "WEAKEST LINK WINS" qui cache "Ep. 02", ou le contrôleur qui cache "IBAT vs IPHASE"). Applique un layout strict par zones, modernise les sous-titres (dynamiques, sans gros encadré gris basique) et ajoute des animations fluides (scale/slide/bounce) sur les assets.

Inspecte le code actuel de génération vidéo/montage et propose-moi un plan d'action étape par étape pour appliquer ces correctifs.
```