# Atelier Pédagogique — Générateur d'Assets & Plans (Cursor)

## 1. Verrouillage Visuel & Anti-Sticker
- **Style** : Illustration BD/vectorielle semi-réaliste, contours noirs nets, zéro contour blanc ou halo.
- **Intégration** : Personnage ancré au sol avec ombre portée douce sur le carrelage. Lumière cohérente depuis la fenêtre à droite et les néons/lampes.
- **Personnage** : Technicienne peau noire/métissée, chignon haut volumineux brun, lunettes sur le front, blouse blanche retroussée sur haut sombre, ceinture à outils marron, pantalon cargo beige, bottines marron.
- **Décor fixe** : Atelier technique (tableau vert avec formules `V=I·R` et `P=U·I` + schémas, affiche bleue à gauche, étagère moteurs à gauche, bureau PC rétro à droite, fenêtre à droite, établi premier plan avec oscilloscope, multimètre, fer à souder, lampe et plan bleu).

---

## 2. Catalogue des Plans Caméra (Shots)
* **Plan 01 — Large Fixe (Vue d'ensemble)** : Cadrage vertical complet identique à la référence. Idéal pour introductions, déplacements et explications globales au tableau.
* **Plan 02 — Moyen Établi (Démonstration)** : Cadrage resserré sur le personnage derrière l'établi, outils et oscilloscope visibles au premier plan.
* **Plan 03 — Rapproché Tableau (Focus Schéma)** : Cadrage buste/bras du personnage à droite du tableau vert, schémas et formules parfaitement lisibles à gauche.
* **Plan 04 — Plan Épaule / Tablette (Analyse)** : Vue de trois-quarts arrière sur le personnage consultant sa tablette ou l'écran vert du PC rétro.

---

## 3. Banque de Poses & Mouvements (Assets à Générer)

### A. Pédagogie & Tableau
* **POSE_01 (Pointer formule)** : Dos/profil 3/4 vers le tableau, tablette main gauche, index droit pointé sur `V=I·R`.
* **POSE_02 (Écrire à la craie)** : Face au tableau, craie blanche en main droite, en train de tracer un schéma électrique.
* **POSE_03 (Comparaison tableau/caméra)** : Corps vers le tableau, tête tournée vers la caméra, main ouverte désignant les engrenages.

### B. Face Caméra (Narration & Rythme)
* **POSE_04 (Accueil / Intro)** : Face caméra au centre, sourire ouvert, tablette sous le bras, main levée en signe de bienvenue.
* **POSE_05 (Explication active)** : Face caméra, buste légèrement penché en avant, deux mains ouvertes en geste pédagogique.
* **POSE_06 (Point clé / Attention)** : Face caméra, expression sérieuse et concentrée, index droit levé pour souligner une règle importante.
* **POSE_07 (Validation / Conclusion)** : Face caméra, sourire confiant, pouce levé ou bras croisés avec tablette en main.

### C. Atelier & Manipulation Technique
* **POSE_08 (Lecture tablette)** : Tête baissée vers la tablette tenue à deux mains, regard analytique.
* **POSE_09 (Mesure oscilloscope)** : Penchée vers l'établi, sonde de multimètre/oscilloscope en main, regard sur l'écran vert.
* **POSE_10 (Lecture plan bleu)** : Deux mains posées sur l'établi de chaque côté du plan technique bleu, regard fixé dessus.
* **POSE_11 (Inspection moteur)** : Près de l'étagère gauche, tenant un petit moteur électrique à deux mains pour l'observer.
* **POSE_12 (Simulation PC)** : Assise ou penchée devant le bureau droit, main sur la souris, regard vers le modèle 3D vert à l'écran.

### D. Transitions & Déplacements
* **MOVE_01 (Marche gauche -> centre)** : Profil droit en mouvement, pas engagé vers le tableau, blouse légèrement en mouvement.
* **MOVE_02 (Marche centre -> établis)** : Trois-quarts face en mouvement vers le premier plan, tablette en main.
* **MOVE_03 (Réflexion)** : Debout immobile, main droite au menton, regard vers le haut/tableau en train de réfléchir.

---

## 4. Template de Prompt (À copier par asset)

```text
[PLAN : insérer Plan 01 à 04] + [POSE : insérer POSE_XX ou MOVE_XX]
Conserver strictement l'atelier technique, l'éclairage, la palette et l'identité du personnage de l'image de référence. Intégration naturelle dans le décor avec ombres portées au sol, même trait encré, aucun effet sticker.