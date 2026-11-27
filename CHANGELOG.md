# Journal des versions

Légende des tests en jeu : ✅ vérifié · ❌ problème · ⏳ pas encore testé

## 0.1.1 — 2026-11-27

Suite au test en vidéo de la 0.1.0 (sons non vérifiables, lame un peu pâle dans le brouillard).

- Bourdonnement et sons de lame plus audibles sur des haut-parleurs d'ordinateur : même note grave
  (90 Hz) mais harmoniques bien plus fortes jusqu'à 450 Hz ; bourdonnement 0,35 → 0,6 ; allumage,
  extinction, mouvements et coups au volume maximal.
- Lame d'un bleu plus franc (modèle 3D, icônes, affiche).
- Lignes de test dans le journal (seulement avec -debug), préfixe [PlasmaSaber] :
  allumage / extinction avec la raison (player, cell empty, no charge, left hands, cell removed),
  refus d'allumer (not in hand, no cell, cell empty), touche pressée, chaque coup (charge avant → après),
  baisse de charge lame allumée tous les 5 %, cellule insérée / retirée avec sa charge, cellule
  fabriquée, « hum start #n » / « hum stop » (si #n augmente toutes les 2 s, le son ne boucle pas seul).

Tests :
- ✅ simulation Lua hors jeu avec les nouvelles lignes de journal
- ⏳ test en jeu

## 0.1.0 — 2026-11-27

Première version.

- Sabre à plasma (arme à deux mains, lame longue, repère du katana) : modèle 3D poignée seule /
  poignée + lame bleue, icône rendue depuis le modèle.
- Allumé : dégâts 7–10, critique 40 %, coupe portes et arbres, sons de lame, lumière autour du
  joueur. Éteint : 0,2–0,4 (une poignée en métal), sons de tuyau.
- Allumer / éteindre : menu « Allumer / Éteindre » du jeu ou touche (Options > Mods).
- Cellule de sabre (200 utilisations) : insérer / retirer par clic droit ; consommée lame allumée
  (240 min de jeu) et à chaque coup (0,5 %) ; rechargeable sur le chargeur de batterie de voiture.
- Recettes : sabre (Électricité 5), cellule (Électricité 3, sort à 25 %). Réparation : 3 pièces
  électroniques. Butin rare.
- Options de partie : durée d'une cellule, charge par coup, dégâts, butin. Français et anglais.

Tests :
- ✅ simulation Lua hors jeu (insertion, allumage, coups, épuisement, retrait, rangement, recette)

Test en jeu du 2026-11-27 (42.22.2, solo, -debug, avec le Retro Ray Gun actif), d'après console.txt :
- ✅ le mod se charge par le lien Workshop, traductions FR/EN chargées, aucune erreur Lua du mod
- ✅ options de partie chargées (CellLifeMinutes 240, HitCost 0.5, DamageMultiplier 1.0,
  LootMultiplier 1.0), à côté de celles du Retro Ray Gun
- ✅ sabre pris en main → état « éteint » appliqué
- ✅ cellule insérée (charge 100 %), puis sabre allumé (état « allumé » appliqué)
D'après la vidéo du joueur (28 s, filmée au téléphone, de jour dans le brouillard) :
- ✅ clic droit sur le sabre : « Allumer » (menu du jeu) et « Retirer la cellule (100 %) » apparaissent
- ✅ message « Cellule : 100 % » au-dessus du personnage à l'allumage
- ✅ lame allumée visible dans les mains (bleu clair), tenue à deux mains, coups avec l'animation du katana
- ✅ des zombies tombent sous les coups
- ⏳ sons et bourdonnement : pas reconnaissables dans le son de la vidéo (bruit de la pièce, haut-parleurs
  qui rendent mal les graves : le bourdonnement est à 90 Hz)
- ⏳ lumière (on est en plein jour), baisse de la charge, extinction automatique, retrait de la cellule,
  chargeur de batterie, recettes, sabre posé au sol, accroche à la ceinture
- ⏳ multijoueur
