# Journal des versions

Légende des tests en jeu : ✅ vérifié · ❌ problème · ⏳ pas encore testé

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
- ⏳ pas visible dans le journal : modèle 3D en main / au sol, lumière, sons, bourdonnement en boucle,
  coups et baisse de la charge, extinction automatique, retrait de la cellule, chargeur de batterie,
  recettes, accroche à la ceinture
- ⏳ multijoueur
