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
- ⏳ chargement du mod dans le jeu, modèle 3D en main / au sol, lumière, sons, bourdonnement en boucle
- ⏳ chargeur de batterie avec la cellule
- ⏳ multijoueur
