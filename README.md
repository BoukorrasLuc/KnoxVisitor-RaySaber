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

## Sources et outils

Les outils sont ceux du Retro Ray Gun, rangés dans `../RetroRayGun/tools/` (non versionné : à
re-télécharger sur une autre machine). `.emmyrc.json` (local, non versionné) pointe dessus.

| Source | Rôle pour ce mod |
|---|---|
| [Umbrella](https://github.com/PZ-Umbrella/Umbrella) (42.22) | API Lua du jeu pour l'éditeur (autocomplétion avec l'extension EmmyLua de VS Code). Les 67 méthodes et les fonctions du jeu appelées par le mod y existent toutes (vérifié par leur nom le 2026-11-27, v0.1.5). |
| [PZ-API-Docs](https://pz-wiki-modding.github.io/PZ-API-Docs/) et [pz-scripts-data](https://github.com/PZ-Wiki-Modding/pz-scripts-data) | Clés des scripts (objets, recettes, sons, modèles, réparation), données de la 42.21. |
| [ZomboidDecompiler](https://github.com/demiurgeQuantified/ZomboidDecompiler) | Téléchargé, pas utilisé : à la place, un petit désassembleur Python (non versionné) lit les classes de `projectzomboid.jar`. |
| Lua du jeu (`media/lua/`) | Modèles suivis : `ISConnectCarBatteryToChargerAction` (actions B42), `ISInventoryPaneContextMenu` (menu Allumer), `PZAPI/ModOptions.lua` (touche et curseur de volume), actions qui suivent un son par son identifiant (`ISHandcraftAction`…). |
| Scripts du jeu (`media/scripts/`) | Le katana (prise en main, `Katana.x`), la pile (`Battery`, maillage de la cellule), les recettes et le chargeur de batterie. |
| `projectzomboid.jar` | Référence en dernier ressort : classes lues pour les points ci-dessous. |
| Journal du jeu (`~/Zomboid/console.txt`) | Tests en jeu lancés avec `-debug` : le mod y écrit des lignes `[PlasmaSaber]`. Résultats dans `CHANGELOG.md`. |

## Comment ça marche (vérifié dans les fichiers du jeu, 42.21 puis 42.22.2)

- Le chargeur du jeu (`IsoCarBatteryCharger`) recharge n'importe quel objet « drainable » ; son
  menu liste les objets qui ont le tag `base:carbattery`. La cellule a ce tag. Vitesse du jeu :
  1/6 de charge par heure de jeu.
- Une arme peut être « allumable » (`ActivatedItem`) : tenue allumée, elle éclaire (lumière blanche,
  la couleur des lumières tenues en main est fixée par le jeu). Vérifié en jeu.
- `HandWeapon:setWeaponSprite` change le modèle 3D et il est sauvegardé ; l'état allumé aussi
  (vérifié en jeu : une partie quittée sabre allumé le retrouve allumé).
- Le modèle est construit dans le repère du katana (`Katana.x`) pour reprendre sa prise en main.
- **Bourdonnement en boucle.** Un son de script avec `loop = true` boucle même quand c'est un fichier
  `.wav` : `GameSoundScript.Load` lit `loop`, et `FMODSoundEmitter$FileSound.tick` passe alors le
  canal en boucle (`FMOD_LOOP_NORMAL`). Vérifié en jeu : lancé une seule fois, il tourne jusqu'à
  l'extinction.
- **Volume du bourdonnement.** `emitter:setVolume(id, v)` multiplie le volume du script pour ce son
  (`FMODSoundEmitter.setVolume`, `Sound.getVolume`). C'est local : en multijoueur, les autres joueurs
  l'entendent au volume du script.
- **Triche « Invisible » du mode debug.** Elle coupe tous les sons du personnage :
  `CharacterSoundEmitter.playSound` renvoie 0 pour un personnage invisible (sauf option de debug
  *playSoundWhenInvisible*). Le mod le détecte et l'écrit dans le journal. Pour tester les sons,
  décocher Invisible (God Mode suffit pour ne pas mourir).
- **Lua du jeu.** Le jeu utilise Kahlua, un Lua 5.1 incomplet : `se/krka/kahlua/stdlib/BaseLib`
  n'enregistre que 18 fonctions de base, sans `next()`. Le mod ne l'utilise pas.
