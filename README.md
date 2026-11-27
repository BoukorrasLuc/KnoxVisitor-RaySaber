# Plasma Saber — mod Project Zomboid (Build 42)

Un sabre à lame de plasma, façon chevalier de l'espace. Allumé, il tranche presque tout ;
éteint, ce n'est qu'une poignée en métal. Il fonctionne avec une **cellule** rechargeable sur le
**chargeur de batterie de voiture** du jeu.

## Dans le jeu

1. **Avoir un sabre** : le fabriquer (Électricité 5, tournevis : tuyau en métal, ampoule bleue,
   amplificateur, 2 fils électriques, 10 pièces électroniques) ou le trouver (rare : laboratoires,
   armée, prêteurs sur gages, magasins de BD).
2. **Avoir une cellule** : la fabriquer (Électricité 3, tournevis : 4 piles, 1 fil électrique,
   3 pièces électroniques ; elle sort chargée à 25 %) ou la trouver (laboratoires, armée, électronique).
3. **Insérer la cellule** : clic droit sur le sabre > *Insérer une cellule* > choisir la cellule.
4. **Allumer** : sabre en main, clic droit > *Allumer*, ou la touche réglable dans
   *Options > Mods > Sabre à plasma* (par défaut : la touche `ù` en AZERTY, `'` en QWERTY).
   La lame éclaire autour de toi. Elle s'éteint seule quand la cellule est vide ou quand tu
   ranges / poses le sabre.
5. **Recharger** : clic droit sur le sabre > *Retirer la cellule*. Prends un *chargeur de batterie*
   (objet du jeu : garages, magasins d'outils), clic droit dessus dans l'inventaire >
   *Placer le chargeur de batterie*. Puis clic droit sur le chargeur au sol > *Chargeur de batterie* >
   *Brancher une batterie de voiture* > ta cellule, et *Allumer*. Il faut du courant (générateur à
   proximité ou secteur). Charge complète : environ 6 heures de jeu.

Options de partie (page *Sabre à plasma*) : durée d'une cellule (240 minutes de jeu allumée),
charge par coup (0,5 %), multiplicateur de dégâts, multiplicateur de butin.

Options du joueur (*Options > Mods > Sabre à plasma*) : la touche pour allumer / éteindre, et le volume
du bourdonnement de la lame (100 = normal, 0 = coupé, jusqu'à 300 ; ne change que ce que tu entends).

## Organisation

| Dossier / fichier | Rôle |
|---|---|
| `mod/` | le mod tel que le jeu le lit (`~/Zomboid/Workshop/PlasmaSaber` est un lien vers ce dossier) |
| `mod/Contents/mods/PlasmaSaber/42/media/scripts/PlasmaSaber/` | objets, modèles, sons, recettes, réparation |
| `.../media/lua/shared/PlasmaSaber/PSB_Core.lua` | état allumé/éteint, charge, consommation, recette de la cellule |
| `.../media/lua/shared/TimedActions/PlasmaSaber/PSB_CellActions.lua` | actions insérer / retirer la cellule |
| `.../media/lua/client/PlasmaSaber/PSB_Client.lua` | menus, touche, bourdonnement, messages |
| `.../media/lua/server/PlasmaSaber/PSB_Loot.lua` | butin |
| `make_model.py` | génère les modèles 3D (`Saber.x`, `SaberLit.x`) et leur texture |
| `make_assets.py` | génère icônes, affiche, texture de la cellule et sons |
| `preview_model.py` | dessine un modèle `.x` en PNG pour le vérifier sans Blender |

Régénérer les fichiers après une modification :

```sh
python3 -I make_model.py mod/Contents/mods/PlasmaSaber/42
python3 -I make_assets.py mod/Contents/mods/PlasmaSaber mod
```

## Comment ça marche (points vérifiés dans les fichiers du jeu 42.21)

- Le chargeur du jeu (`IsoCarBatteryCharger`) recharge n'importe quel objet « drainable » ; son
  menu liste les objets qui ont le tag `base:carbattery`. La cellule a ce tag. Vitesse du jeu :
  1/6 de charge par heure de jeu.
- Une arme peut être « allumable » (`ActivatedItem`) : tenue allumée, elle éclaire (lumière blanche,
  la couleur des lumières tenues en main est fixée par le jeu).
- `HandWeapon:setWeaponSprite` change le modèle 3D et il est sauvegardé ; l'état allumé aussi.
- Le modèle est construit dans le repère du katana (`Katana.x`) pour reprendre sa prise en main.
