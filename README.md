# Plasma Saber — mod Project Zomboid (Build 42)

![Affiche du mod Plasma Saber : le sabre allumé, lame bleue](docs/images/affiche.png)

Un sabre à lame de plasma, façon chevalier de l'espace. Allumé, il tranche presque tout et éclaire
autour de toi ; éteint, ce n'est qu'une poignée en métal. Il fonctionne avec une **cellule** qu'on
insère dans la poignée et qu'on recharge (en principe) sur le **chargeur de batterie** du jeu.

Version **0.1.5** · jeu **42.22.2** · solo (multijoueur : **non testé**).
L'état des tests en jeu de chaque version est dans [CHANGELOG.md](CHANGELOG.md).

> ⚠️ **À savoir avant de jouer** (détails dans [Limites connues](#limites-connues)) :
> d'après le code du jeu, le chargeur de batterie **ne recharge pas** la cellule tant que tu restes à côté
> (pas encore vérifié en jeu),
> et le sabre comme la cellule **n'apparaissent jamais dans les laboratoires**, contrairement à ce qui était
> prévu. Corrections proposées pour la version 0.1.6.

## Aperçu

| | Objet | Ce que c'est |
|---|---|---|
| <img src="docs/images/icone_sabre_plasma.png" width="64" alt="Icône du sabre à plasma"> | **Sabre à plasma** | arme à deux mains (*Armes tranchantes longues*). Il est livré **sans cellule**. |
| <img src="docs/images/icone_cellule_sabre.png" width="64" alt="Icône de la cellule de sabre à plasma"> | **Cellule de sabre à plasma** | la « pile » du sabre. Sa charge s'affiche en % dans les menus. |

Noms internes (pour les commandes d'administrateur) : `PlasmaSaber.PlasmaSaber` et `PlasmaSaber.SaberCell`.

![Le sabre éteint vu de côté, de dessus et de trois quarts : poignée chromée, anneaux noirs, bouton rouge](docs/images/rendu_sabre_eteint.png)
*Sabre éteint : la poignée seule (modèle 3D du mod, rendu sans le jeu, agrandi : elle est plus courte que la lame).*

![Le sabre allumé vu de côté, de dessus et de trois quarts : la même poignée avec une longue lame bleue](docs/images/rendu_sabre_allume.png)
*Sabre allumé : la lame bleue apparaît (rendu sans le jeu, pas encore de capture en jeu).*

## Où le trouver

### Sur la carte

Le sabre est **très rare** : en général moins d'une chance sur 100 par meuble fouillé, même au bon endroit. La
cellule est plus courante. La dernière colonne donne la chance qu'**un** meuble de ce type contienne
l'objet, avec le préréglage *Apocalypse* et l'option du mod à 1.

| Objet | Où chercher (pièce, meuble) | Villes | Chance par meuble |
|---|---|---|---|
| Sabre à plasma | **comptoir des magasins de BD** (un par magasin) | Muldraugh, West Point, Louisville, loin au sud-ouest d'Irvington | ≈ 0,5 % |
| Sabre à plasma | caisses militaires rangées dans un bureau | rares, surtout autour des bases militaires ⏳ | ≈ 0,7 % |
| Sabre à plasma | **entrepôts militaires** (étagères métalliques, caisses militaires) | Knox Boundary Camp (au nord-ouest de Valley Station), au nord et au nord-est de Valley Station, au nord-ouest de Brandenburg, à l'ouest et au sud-est d'Echo Creek, Louisville | ≈ 0,3 % |
| Sabre à plasma | armoire à fusils du bureau du prêteur sur gages (près du Havisham Hotel), seulement si c'est le bon modèle d'armoire | Louisville | ≈ 1,2 % |
| Sabre à plasma | **prêteurs sur gages** (comptoir, étagères, réserve) | Louisville, Rosewood, Brandenburg, Muldraugh | ≈ 0,03 à 0,1 % |
| Cellule | caisses militaires rangées dans un bureau | voir le sabre | ≈ 6 % |
| Cellule | **usine de radios** et entrepôts radio (armoires à outils, autres meubles) | Louisville, West Point, près de l'aéroport de Louisville | ≈ 3 % |
| Cellule | **magasins d'électronique** : petites boîtes (≈ 3 %), comptoir (≈ 1 %) | Louisville (4), Riverside (3), Muldraugh (S Main St, au nord de la ville), West Point, Fallas Lake, Brandenburg, Ekron, près du Crossroads Mall (13 magasins) | ≈ 1 à 3 % |
| Cellule | **entrepôts militaires** (étagères métalliques, caisses militaires) | voir le sabre | ≈ 2,5 à 3 % |
| Cellule | **prêteurs sur gages** (comptoir, étagères, bureau, réserve) | voir le sabre | ≈ 0,2 à 1 % |
| Cellule | **cartons, caisses et casiers des maisons** (chambres, placards, greniers, garages, remises, salons, couloirs, garde-meubles) | partout | ≈ 0,1 à 0,4 % (mais il y en a partout ; plus dans les zones pleines de zombies, selon les options) |

⚠️ **Laboratoires : jamais** (liste `LaboratoryLockers` tirée par aucune pièce). Le mod devait aussi mettre
le sabre et la cellule dans les laboratoires, mais ce butin n'apparaît jamais en 42.22.2. À corriger en 0.1.6
(voir [Limites connues](#limites-connues)).

Une cellule trouvée hors d'un magasin n'est pas forcément pleine : le jeu lui donne parfois une charge au
hasard (4 fois sur 10). En magasin, elle est pleine.

L'option de partie **Multiplicateur de butin du sabre** (0 à 5, 1 par défaut) rend le sabre et la cellule
à peu près autant de fois plus fréquents ; à 0, ils n'apparaissent pas. Les réglages de rareté du butin de
la partie comptent aussi : *Apocalypse* met *Armes de mêlée* (le sabre) à 0,6 et *Autres* (la cellule) à 0,8.

![Carte du comté : 15 exemples d'endroits où chercher le sabre et la cellule, numérotés](docs/images/ou_trouver.png)
*Exemples : les 4 magasins de BD, l'armoire à fusils du prêteur de Louisville, des entrepôts militaires, des
prêteurs sur gages et l'usine de radios. Les 13 magasins d'électronique et les maisons ne sont pas marqués ;
les adresses sont dans le tableau dépliable plus bas.*

| Muldraugh | West Point |
|---|---|
| ![Plan de Muldraugh, Perrine St : 1 magasin de BD, 2 prêteur sur gages](docs/images/carte_muldraugh.png) | ![Plan de West Point : 1 magasin de BD sur 6th St, 2 magasin d'électronique sur 5th St, 3 entrepôt radio](docs/images/carte_west_point.png) |

La carte du jeu (touche M) n'affiche pas de coordonnées : repère-toi à la ville et à la rue (option
*Nom des rues* de la carte). Les coordonnées servent en mode debug (téléportation) ou à un administrateur.

<details><summary>Les adresses (coordonnées x, y, étage)</summary>

| Lieu | Où | Rue | x, y, étage |
|---|---|---|---|
| **Magasin de BD** (sabre) | Louisville | Fresno St | 12723, 1538, 7 |
| Magasin de BD | Muldraugh | Perrine St | 10757, 10358, 0 |
| Magasin de BD | West Point | 6th St | 11786, 6879, 0 |
| Magasin de BD | loin au sud-ouest d'Irvington | West St | 1764, 14786, 0 |
| **Armoire à fusils**, bureau du prêteur sur gages (sabre) | Louisville | Scholars Lane | 12482, 1384, 0 |
| **Entrepôt militaire** (sabre, cellule) | Louisville | South Dr | 12720, 3969, 0 |
| Entrepôt militaire | Knox Boundary Camp, au nord-ouest de Valley Station | Dixie Highway (Route 31W) | 12496, 4318, 0 · 12528, 4238, 0 · 12528, 4206, 2 · 12536, 4240, 0 |
| Entrepôt militaire | Knox Boundary Camp | Station Road | 12528, 4348, 2 |
| Entrepôt militaire | Knox Boundary Camp | | 12586, 4242, 0 |
| Entrepôt militaire | au nord de Valley Station | South Park Road ; Rose Dr | 13436, 4076, 0 · 13618, 4098, 2 |
| Entrepôt militaire | au nord-est de Valley Station | Smuggler's Road ; Holly Road ; Ashville Road | 14542, 4013, 0 · 15588, 3911, 0 · 15628, 3920, 0 · 15650, 3944, 2 |
| Entrepôt militaire | au nord-ouest de Brandenburg | KY-60 | 1504, 5524, 0 · 1515, 5532, 0 · 1516, 5622, 2 |
| Entrepôt militaire | à l'ouest d'Echo Creek | | 2618, 10928, 0 |
| Entrepôt militaire (sous-sol) | au sud-est d'Echo Creek | | 5546, 12468, -16 |
| **Prêteur sur gages** (sabre, cellule) | Muldraugh | Perrine St | 10762, 10336, 0 |
| Prêteur sur gages | Louisville | 2nd St ; Load Haul St ; Scholars Lane ; Waverly St | 12373, 1469, 0 · 12323, 1330, 0 · 12489, 1384, 0 · 13122, 2975, 0 |
| Prêteur sur gages | Rosewood | Frederick Lane ; Rosewood Road | 8059, 11598, 0 · 8248, 11866, 0 |
| Prêteur sur gages | Brandenburg | Main St | 1996, 6379, 0 |
| **Usine de radios** (cellule) | Louisville | Dixie Highway (Route 31W) | 12552, 3700, 0 (usine) · 12572, 3702, 0 · 12565, 3712, 0 |
| Entrepôt radio | West Point | | 12021, 7134, 0 |
| Entrepôt radio | près de l'aéroport de Louisville | Terminal Dr | 15595, 2786, 0 |
| **Magasin d'électronique** (cellule) | Muldraugh, au nord de la ville | S Main St | 10617, 9604, 0 |
| Magasin d'électronique | West Point | 5th St | 11862, 6818, 0 |
| Magasin d'électronique | Louisville | W Market St (Grand Ohio Mall) ; E Liberty St ; Music Hall St | 13414, 1478, 0 · 13170, 1644, 0 · 12524, 1674, 0 · 13551, 1317, 2 |
| Magasin d'électronique | Riverside | Johannes Jr St ; E Main St | 6191, 5359, 0 · 6655, 5258, -1 · 6237, 5206, -1 |
| Magasin d'électronique | Fallas Lake | Main St | 7293, 8347, 0 |
| Magasin d'électronique | Brandenburg | Old Ekron Road | 2015, 6392, 0 |
| Magasin d'électronique | Ekron | Hutchins Dr | 442, 9794, 0 |
| Magasin d'électronique | près du Crossroads Mall, au sud-est de Valley Station | | 13952, 5832, 0 |

</details>

### Le fabriquer

Les deux recettes sont **connues dès le départ** (pas de livre ni de magazine). Elles se font en main,
dans la fenêtre d'artisanat, catégorie *Électricité*. Il faut un **tournevis**, qui est gardé (il peut
s'user un peu) : *Tournevis*, *Tournevis improvisé*, *Outil multifonction* ou *Couteau suisse*.

| Recette | Compétence | Ingrédients | Résultat |
|---|---|---|---|
| *Assembler un sabre à plasma* | Électricité 5 | 1 *Tuyau en métal*, 1 *Ampoule - Bleue*, 1 *Amplificateur* (pas cassé), 2 *Fil électrique*, 10 *Pièces électroniques* | un sabre **sans cellule** (+40 XP Électricité) |
| *Fabriquer une cellule de sabre à plasma* | Électricité 3 | 4 *Pile* (même vides), 1 *Fil électrique*, 3 *Pièces électroniques* | une cellule **chargée à 25 %** (+10 XP Électricité) |

Où trouver les ingrédients :

| Ingrédient | Où le trouver |
|---|---|
| *Tuyau en métal* | quincailleries (rayon métal), ateliers de métallerie, garages des maisons |
| *Ampoule - Bleue* | magasins d'électronique, rayon ampoules des Gigamart et des bazars, décorations de fêtes des maisons |
| *Amplificateur* (le plus dur) | étagères métalliques des magasins d'électronique, caisses d'ingénieur des maisons, ou démonter un *Haut-parleur* avec un tournevis |
| *Fil électrique* | entrepôts militaires, cartons d'électronique des maisons, garages de mécanicien, magasins de pièces auto |
| *Pièces électroniques* | démonter des appareils (lampes de poche, appareils photo, lecteurs CD, télécommandes…) avec un tournevis ; labos des écoles ; magasins d'électronique |
| *Pile* | magasins d'électronique (en *Boîte de piles* : 12 piles), postes de sécurité, placards |

Un **magasin d'électronique** réunit presque tout : amplificateur, ampoule bleue, pièces électroniques,
piles et cellules toutes faites. Il y en a 13 : Louisville (4), Riverside (3), Muldraugh, West Point, Fallas
Lake, Brandenburg, Ekron et près du Crossroads Mall.

## Installer

Le mod n'est pas encore sur le Workshop : il se partage en fichier zip (dossier `PlasmaSaber` + mode
d'emploi `LISEZ-MOI.txt`).

1. Ferme le jeu et copie le dossier `PlasmaSaber` dans le dossier des mods :
   `C:\Users\<ton nom>\Zomboid\mods\` sous Windows, `~/Zomboid/mods/` sous Mac et Linux. Tu dois obtenir
   `Zomboid/mods/PlasmaSaber/42/mod.info`.
2. Lance le jeu : menu principal > *Mods*, coche **Plasma Saber**.
3. Crée une nouvelle partie, ou active le mod pour ta partie en la chargeant.

## Compatibilité

- **Jeu** : Build 42, version 42.22 ou plus récente ; testé en 42.22.2.
- **Mod ID** : `PlasmaSaber`. Pas encore publié sur le Workshop (pas de Workshop ID).
- **Solo** : testé. **Multijoueur** : pas testé ; le serveur et chaque joueur doivent avoir le mod.
- **Autres mods** : testé avec le Retro Ray Gun (même auteur), sans conflit. Le mod ajoute des objets aux
  listes de butin du jeu sans en retirer, et passe la main au jeu pour tous les autres objets du menu
  *Allumer / Éteindre*.

## Langues

Français et anglais (noms des objets, menus, messages, options). Le jeu choisit selon sa langue.

## Dans le jeu

1. **Insérer une cellule** : clic droit sur le sabre (dans l'inventaire) > *Insérer une cellule* > choisis
   la cellule ; chacune est affichée avec sa charge. Sans cellule sur toi, l'option est grisée.
2. **Allumer** : prends le sabre en main, clic droit dessus > *Allumer*, ou la touche **ù** (clavier
   AZERTY ; `'` en QWERTY ; joueur 1 en écran partagé), réglable dans *OPTIONS > MODS > Sabre à plasma*. Un message
   « Cellule : 87 % » s'affiche, la lame apparaît et éclaire autour de toi. Sans cellule ou cellule vide :
   grésillement et message « Pas de cellule » / « Cellule vide ».
3. **Se battre** : allumé, le sabre est une arme redoutable (tableau ci-dessous). Chaque zombie touché retire
   **0,5 %** de charge ; un coup qui en touche 3 retire donc 1,5 %. Lame allumée, la cellule se vide aussi
   toute seule en **240 minutes de jeu** (15 minutes réelles avec la durée de journée par défaut). À 10 % :
   message « Cellule faible ». À 0 % : « Cellule épuisée » et la lame s'éteint.
4. **Éteindre** : clic droit > *Éteindre*, ou la même touche. La lame s'éteint aussi toute seule quand tu
   ranges, poses ou lâches le sabre, et quand tu retires la cellule.
5. **Retirer la cellule** : clic droit sur le sabre > *Retirer la cellule (87 %)* : elle revient dans ton
   inventaire avec sa charge.
6. **Recharger la cellule** sur le chargeur de batterie du jeu :
   1. trouve un *Chargeur de batterie* : surtout dans les **magasins de pièces auto**, les garages de
      mécanicien, les stations-service, les garages des maisons, les armoires à outils, et sur le plateau des
      dépanneuses et des camions de pompiers ou de l'armée (pas dans les quincailleries) ;
   2. clic droit dessus dans l'inventaire > *Placer le chargeur de batterie* : il est posé sur ta case ;
   3. il faut du courant : un générateur à portée, ou le secteur **à l'intérieur d'une pièce** ;
   4. clic droit sur le chargeur > *Chargeur de batterie* > *Brancher une batterie de voiture* > ta cellule
      (seules les cellules pas pleines sont proposées), puis *Allumer* ;
   5. pour la reprendre : *Chargeur de batterie* > *Retirer la batterie*.

   ⚠️ D'après le code du jeu, la charge de la cellule **ne monte pas tant que tu restes à côté** ; elle
   pourrait monter d'un coup quand tu reviens après une longue absence (voir [Limites connues](#limites-connues)).
   Rien de cela n'est encore vérifié en jeu.
7. **Réparer** : clic droit sur le sabre abîmé > *Réparer Sabre à plasma* > 3 *Pièces électroniques* ou
   1 *Sabre à plasma*, avec Électricité 4. La réparation peut rater (l'info-bulle donne la chance de succès).
   Réparer avec un autre sabre **détruit** ce sabre, et la cellule qui est dedans : retire-la d'abord. Un sabre
   **cassé** ne se répare plus (règle du jeu).

| | Éteint | Allumé | Katana du jeu, pour comparer |
|---|---|---|---|
| Dégâts | 0,2 – 0,4 | **7 – 10** (× option *Multiplicateur de dégâts*) | 8 |
| Chance de critique | 5 % | **40 %** | 35 % |
| Dégâts aux portes / aux arbres | 1 / 0 | 15 / 10 | 8 / 1 |
| Dégâts des coups critiques | × 4 | × 4 | × 6 |
| Solidité | 20, s'use 1 coup sur 40 | 20, s'use 1 coup sur 40 | 10, s'use 1 coup sur 15 |
| Sons | ceux du tuyau en plomb | mouvement et coups : sons de lame du mod (le reste : tuyau en plomb) | |
| Lumière | non | oui, rayon 5 | |

Dans les deux états : arme à deux mains (*Armes tranchantes longues*), jusqu'à 3 cibles par coup, poids 1,2,
s'accroche comme un couteau.

**Options de partie** (page *Sabre à plasma*, à la création de la partie) :

| Option | Défaut | Bornes |
|---|---|---|
| *Durée d'une cellule (minutes de jeu)* | 240 | 10 – 10 000 |
| *Charge utilisée par coup (%)* | 0,5 | 0 – 10 |
| *Multiplicateur de dégâts du sabre* | 1 | 0,25 – 3 |
| *Multiplicateur de butin du sabre* | 1 | 0 – 5 |

**Options du joueur** (*OPTIONS > MODS > Sabre à plasma*) : la touche *Allumer / éteindre le sabre*
(ù par défaut) et le *Volume du bourdonnement de la lame* (100 = normal, 0 = coupé, jusqu'à 300 ; ne change
que ce que tu entends).

## Comment ça marche

En une phrase : le sabre est une arme « allumable » du jeu ; le mod garde la charge de la cellule dans le
sabre, la fait baisser quand la lame est allumée, et change le modèle 3D, les dégâts et les sons selon que
la lame est allumée ou non.

- **Allumé / éteint.** Le sabre a `ActivatedItem = true` dans son script : le jeu lui donne le menu
  *Allumer / Éteindre* et, allumé en main, une lumière (portée 5, force 0,8 ; couleur blanc chaud fixée par
  le jeu). Le mod remplace ce menu pour le sabre afin de vérifier la cellule (vérifié :
  `ISInventoryPaneContextMenu.onActivateItem`, `IsoGameCharacter$TorchInfo`, 42.22.2 ; lumière vérifiée en
  jeu, v0.1.3).
- **Modèle, dégâts, sons.** `applyState` (`PSB_Core.lua`) change le modèle 3D (`setWeaponSprite` : poignée
  seule ou poignée + lame), les dégâts, le critique, les dégâts aux portes et aux arbres et les sons de coup.
  Le modèle et l'état allumé sont sauvegardés (vérifié : `HandWeapon.save`, `InventoryItem.save` ; vérifié en
  jeu, v0.1.2 : une partie quittée sabre allumé le retrouve allumé).
- **Prise en main.** Le modèle est construit dans le repère du katana du jeu (`Katana.x`) et reprend ses
  points d'attache : le sabre se tient et frappe comme un katana (vérifié en jeu, v0.1.0).
- **La cellule.** Une fois insérée, elle n'existe plus comme objet : sa charge (de 0 à 1) est gardée dans
  les données du sabre (`modData.PSB_cell`), et une cellule identique est recréée quand on la retire. Insérer
  et retirer sont des actions du Build 42 dont la fonction `complete()` fait le travail, en solo comme sur
  un serveur (modèle suivi : `ISConnectCarBatteryToChargerAction`). Vérifié en jeu, v0.1.2.
- **Consommation.** Chaque minute de jeu (`EveryOneMinute`), une lame allumée et tenue en main perd
  1/240 de charge ; chaque personnage touché (`OnWeaponHitCharacter`, déclenché une fois par cible) en
  retire 0,5 %. Vérifié en jeu, v0.1.1 et v0.1.2.
- **Chargeur de batterie.** Son menu propose les objets qui ont le tag `base:carbattery` et ne sont pas
  pleins : la cellule a ce tag. À chaque image, `IsoCarBatteryCharger.update` calcule la nouvelle charge
  (1/6 par heure de jeu, depuis sa dernière mise à jour) puis l'arrondit **vers le bas** en nombre
  d'« utilisations ». La cellule n'en a que 200 : à 60 images/s avec la journée de 1 h 30, le gain d'une image
  vaut environ 0,0025 utilisation et l'arrondi le ramène à 0. Une batterie de voiture (100 000 utilisations)
  se charge, elle, jusqu'à environ 74 images/s. L'heure de la dernière mise à jour est sauvegardée : si la
  zone du chargeur cesse d'être chargée (joueur parti loin), toutes les heures d'absence pourraient compter
  d'un coup au retour, environ +17 % par heure, s'il y a du courant (vérifié : bytecode de
  `IsoCarBatteryCharger.update`, `save` et `load`, 42.22.2 ; simulation ; ⏳ rien de cela n'est testé en jeu).
- **Bourdonnement.** Le son `PSB_Hum` a `loop = true` : il boucle tout seul, même si c'est un fichier
  `.wav` (vérifié : `GameSoundScript.Load`, `FMODSoundEmitter$FileSound.tick` ; vérifié en jeu, v0.1.2). Son
  volume est réglé par `emitter:setVolume(id, v)`, qui ne vaut que pour ce joueur (vérifié :
  `FMODSoundEmitter.setVolume`, `FMODSoundEmitter$Sound.getVolume`).
- **Triche « Invisible » du mode debug.** Elle coupe tous les sons du personnage :
  `CharacterSoundEmitter.playSound` renvoie 0 pour un personnage invisible. Le mod le détecte et l'écrit dans
  le journal. Pour tester les sons, décocher Invisible (God Mode suffit pour ne pas mourir).
- **Butin.** `PSB_Loot.lua` ajoute le sabre et la cellule aux listes du jeu (`ProceduralDistributions`) au
  chargement (`OnPreDistributionMerge`), avec un poids multiplié par l'option de butin, puis recalcule si
  l'option de la sauvegarde est différente (`OnInitGlobalModData`). Le jeu tire chaque objet d'une liste
  séparément : un poids *p* donne environ *p* % de chances par tirage, multiplié par le réglage de rareté
  de sa catégorie (*Armes de mêlée* pour le sabre, *Autres* pour la cellule) ; la cellule, contrairement au
  sabre, gagne un bonus dans les zones pleines de zombies si l'option du jeu le prévoit (nul avec
  *Apocalypse*). Chaque meuble choisit d'abord une liste parmi plusieurs (vérifié :
  `ItemPickerJava.rollProceduralItemInternal`, `doRollItemInternal`, `getActualSpawnChance`, 42.22.2 ;
  ⏳ butin pas encore vu en jeu).
- **Lua du jeu.** Le jeu utilise Kahlua, un Lua 5.1 incomplet : il n'a pas `next()`, par exemple.
  Le mod n'utilise que des fonctions présentes (vérifié : `se/krka/kahlua/stdlib/BaseLib`, `stdlib.lua`).

## Limites connues

| Problème | Ce qui se passe | Correction proposée |
|---|---|---|
| ⚠️ Le chargeur ne recharge pas la cellule | tant que tu restes à côté, la charge reste la même ; elle pourrait monter d'un coup après une absence (code du jeu, voir ci-dessus ; ⏳ à confirmer en jeu). L'info-bulle de la cellule, la description du mod et la page Workshop promettent encore une recharge en 6 heures | 0.1.6 : donner à la cellule beaucoup plus d'« utilisations » (comme une batterie de voiture ou plus), ou recharger la cellule par le mod ; corriger les textes |
| ⚠️ Rien dans les laboratoires | la liste `LaboratoryLockers` n'est tirée par aucune pièce ; la page Workshop parle encore des laboratoires | 0.1.6 : liste `TestingLab` (bureaux et meubles des laboratoires) à la place |
| L'armoire à fusils du prêteur sur gages | n'existe qu'à un endroit de la carte (Louisville) | à décider |
| Multijoueur | jamais testé. D'après le code, le bourdonnement peut ne pas s'arrêter chez les **autres** joueurs (l'arrêt par nom n'est pas envoyé sur le réseau) | 0.1.6 : arrêter le son par son identifiant (`emitter:stopSound`), qui prévient les autres |
| Info-bulle « 10 minutes réelles » | avec la journée par défaut de la 42.22.2 (1 h 30), 240 minutes de jeu font 15 minutes réelles | 0.1.6 : corriger le texte |
| Volume du bourdonnement | le réglage ne change que ce que tu entends ; les autres joueurs l'entendent au volume de base | — |
| Couleur de la lumière | blanc chaud, fixée par le jeu pour les lumières tenues en main | — |

Pas encore testé en jeu : le curseur de volume, la touche du clavier, la cellule qui se vide jusqu'au bout,
le chargeur, les recettes, la réparation, le butin, le sabre posé au sol ou à la ceinture, le multijoueur
(voir [CHANGELOG.md](CHANGELOG.md)).

## Questions fréquentes

**Le sabre ne s'allume pas.** Il doit être **en main** : sinon l'option *Allumer* n'apparaît pas et la
touche ne fait rien. Il doit aussi contenir une cellule chargée : sinon un grésillement et le message « Pas de
cellule » ou « Cellule vide ».

**Je n'entends pas le bourdonnement.** Regarde le réglage *Volume du bourdonnement de la lame* dans
*OPTIONS > MODS > Sabre à plasma* (0 = coupé). En mode debug, la triche « Invisible » coupe tous les sons
du personnage.

**Ma cellule ne se recharge pas sur le chargeur.** C'est un problème connu (voir
[Limites connues](#limites-connues)) : en attendant la correction, fabrique une nouvelle cellule (elle sort
à 25 %) ou trouve-en une. Si tu veux essayer : laisse la cellule sur le chargeur allumé, pars loin quelques
heures de jeu, puis reviens et regarde sa charge ; dis à l'auteur si elle a monté.

**Le sabre se trouve où, le plus sûrement ?** Le fabriquer est plus sûr que le chercher : Électricité 5 et
un passage dans un magasin d'électronique (voir [Le fabriquer](#le-fabriquer)). Sinon, les meubles les plus
favorables sont l'armoire à fusils du prêteur sur gages de Louisville (≈ 1,2 %), les caisses militaires
rangées dans un bureau (≈ 0,7 %), puis le comptoir des magasins de BD (≈ 0,5 %) et les entrepôts militaires.

## Signaler un bug

Préviens l'auteur (la personne qui t'a donné le mod) en donnant la version du mod (0.1.5), celle du jeu, et
ce que tu faisais. Le mieux :
lance le jeu avec l'option `-debug`, refais le problème, puis envoie le fichier `Zomboid/console.txt` (dans
ton dossier personnel). Le mod y écrit des lignes `[PlasmaSaber]` qui disent ce qu'il a fait.

## Droits

Pas encore de licence : par défaut, l'auteur garde tous les droits sur le mod et ses fichiers. Pour
le republier ou en réutiliser une partie, demande-lui d'abord. Le mod ne contient aucun fichier d'un autre
auteur (voir [Sources et outils](#sources-et-outils)).

## Pour développer

| Dossier / fichier | Rôle |
|---|---|
| `mod/` | le mod tel que le jeu le lit (`~/Zomboid/Workshop/PlasmaSaber` est un lien vers ce dossier) |
| `mod/Contents/mods/PlasmaSaber/42/media/scripts/PlasmaSaber/` | objets, modèles, sons, recettes, réparation |
| `.../media/lua/shared/PlasmaSaber/PSB_Core.lua` | état allumé/éteint, charge, consommation, recette de la cellule |
| `.../media/lua/shared/TimedActions/PlasmaSaber/PSB_CellActions.lua` | actions insérer / retirer la cellule |
| `.../media/lua/client/PlasmaSaber/PSB_Client.lua` | menus, touche, bourdonnement, messages, options du joueur |
| `.../media/lua/server/PlasmaSaber/PSB_Loot.lua` | butin |
| `make_model.py` | génère les modèles 3D (`Saber.x`, `SaberLit.x`) et leur texture |
| `make_assets.py` | génère icônes, affiche, texture de la cellule et sons |
| `preview_model.py` | dessine un modèle `.x` en PNG pour le vérifier sans Blender |
| `dev/test_saber.lua` | banc d'essai hors jeu (faux objets du jeu) : doit finir par « ALL OK » |
| `dev/disasm.py` | désassemble une méthode d'une classe Java du jeu (`projectzomboid.jar`) |
| `dev/hum_variants.py` | prototypes du bourdonnement et mesures (v0.1.3) |
| `docs/images/` | images de ce README |

Installation pour développer : lien symbolique de `~/Zomboid/Workshop/PlasmaSaber` vers le dossier `mod/`
de ce dépôt, puis activer le mod dans le jeu. Lancer le jeu avec `-debug` pour avoir les lignes de test
`[PlasmaSaber]` dans `~/Zomboid/console.txt`.

```sh
python3 -I -B make_model.py mod/Contents/mods/PlasmaSaber/42          # modèles 3D
python3 -I -B make_assets.py mod/Contents/mods/PlasmaSaber mod        # icônes, affiche, sons
lua dev/test_saber.lua mod/Contents/mods/PlasmaSaber/42/media         # test hors jeu
```

## Sources et outils

Tout ce sur quoi le mod s'appuie. Quand les sources se contredisent, c'est le code du jeu qui a raison.

### Ressources de tiers incluses

Aucune : tout ce que contient le mod a été fabriqué dans ce dépôt, donc aucun crédit à donner. Relancés dans
un dossier vide, `make_model.py` puis `make_assets.py` redonnent les 22 fichiers du mod (2 modèles, 7 images,
13 sons) à l'identique (vérifié le 2026-11-27). Ce que le mod prend au jeu est appelé par son nom, jamais
copié :

| Fichiers du mod | Fabriqués par | Ce qui vient du jeu |
|---|---|---|
| modèles `Saber.x`, `SaberLit.x` et leur texture | `make_model.py` (formes calculées) | seulement le repère et les points d'attache du katana (`Katana.x`), en chiffres |
| texture de la cellule | `make_assets.py` (dessinée) | la disposition de la texture de la pile ; le maillage de la pile (`WorldItems/Battery`) est utilisé par son nom |
| icônes, affiche | `make_assets.py`, rendu avec `preview_model.py` | rien |
| 13 sons `PSB_*.wav` | `make_assets.py` (synthétisés) | rien ; sabre éteint : sons du tuyau en plomb du jeu, par leur nom |
| images du README | `preview_model.py`, `png_tools.py`, `pz_map.py` (carte dessinée d'après les fichiers de carte du jeu) | les données de carte (`worldmap.xml`, noms de rues), lues sans être copiées |

### Code du jeu (42.22.2)

| Comportement | Vérifié dans |
|---|---|
| Le chargeur accepte tout objet « drainable » ; vitesse 1/6 par heure, charge arrondie vers le bas en utilisations ; courant : générateur ou secteur dans une pièce | `IsoCarBatteryCharger.update` (`projectzomboid.jar`) |
| Son menu propose les objets qui ont le tag `base:carbattery` et ne sont pas pleins | `ISWorldObjectContextMenu.lua` (`handleCarBatteryCharger`) |
| Menu *Allumer / Éteindre* d'un objet tenu en main | `ISInventoryPaneContextMenu.lua` (`onActivateItem`) |
| Lumière d'un objet allumé tenu en main, couleur fixée | `IsoGameCharacter$TorchInfo.set`, `LightingJNI.checkTorch` |
| Modèle, état allumé et `modData` sauvegardés | `HandWeapon.save`, `InventoryItem.save` |
| Prise en main du katana | `media/scripts/generated/models_weapons.txt` (`Katana`), `media/models_X/weapons/2handed/Katana.x` |
| Un son de script `loop = true` boucle, même en `.wav` | `GameSoundScript.Load`, `FMODSoundEmitter$FileSound.tick` |
| Volume d'un son en cours, pour ce joueur | `CharacterSoundEmitter.setVolume`, `FMODSoundEmitter.setVolume`, `FMODSoundEmitter$Sound.getVolume` |
| Arrêt d'un son : par identifiant envoyé aux autres joueurs, par nom non | `FMODSoundEmitter.stopSound` (`sendStopSound`), `FMODSoundEmitter.stopSoundByName` |
| Triche « Invisible » : sons du personnage coupés | `CharacterSoundEmitter.playSound` |
| Butin : chaque objet tiré séparément, poids ≈ % par tirage ; listes tirées par les pièces | `ItemPickerJava.doRollItemInternal`, `getActualSpawnChance` ; `media/lua/server/Items/Distributions.lua`, `ProceduralDistributions.lua` |
| Recette de la cellule : `flags[ItemCount]`, fonction `OnCreate(recette, personnage)` | `InputScript`, `CraftRecipeData.luaCallOnCreate` |
| Recettes connues sans livre (`NeedToBeLearn` absent = faux) | `CraftRecipe.Load` |
| Durée de journée par défaut : 1 h 30 | `SandboxOptions` (`DayLength` = 4), `media/lua/shared/Sandbox/*.lua` |
| Rareté du butin des préréglages (Apocalypse : armes 0,6, autres 0,8) | `media/lua/shared/Sandbox/Apocalypse.lua` |
| Fonctions Lua de base de Kahlua (sans `next`) | `se/krka/kahlua/stdlib/BaseLib`, `stdlib.lua` |
| Modèles de code suivis : actions B42, son suivi par identifiant, options du joueur | `ISConnectCarBatteryToChargerAction.lua`, `ISHandcraftAction.lua`, `PZAPI/ModOptions.lua` |

### Documentation et outils de la communauté

| Source | Rôle pour ce mod |
|---|---|
| [Umbrella](https://github.com/PZ-Umbrella/Umbrella) (42.22.2) | API Lua du jeu pour l'éditeur (extension EmmyLua de VS Code, via `.emmyrc.json`, non versionné). Les méthodes, fonctions et événements appelés par le mod y existent tous (vérifié par leur nom, v0.1.5). |
| [PZ-API-Docs](https://pz-wiki-modding.github.io/PZ-API-Docs/) et [pz-scripts-data](https://github.com/PZ-Wiki-Modding/pz-scripts-data) | clés des scripts : toutes celles du mod existent ; `KnockdownMod` (copié du katana) est obsolète et sans effet (données 42.21.0 ; le site affiche la 42.22.2) |
| [ZomboidDecompiler](https://github.com/demiurgeQuantified/ZomboidDecompiler) | téléchargé, pas utilisé (dépôt archivé) : le code Java est lu avec de petits désassembleurs (`dev/disasm.py`) |

Umbrella, PZ-API-Docs et ZomboidDecompiler sont téléchargés sur la machine de l'auteur, dans un dossier
`tools/` non versionné (à re-télécharger depuis les liens ci-dessus). PZwiki bloque la lecture automatique :
il n'a pas servi de source.

### Mods d'autres auteurs étudiés

Aucun.

### Outils

| Outil | Rôle |
|---|---|
| `make_model.py`, `make_assets.py`, `preview_model.py` | modèles, textures, icônes, affiche, sons ; rendu d'un modèle `.x` |
| `dev/test_saber.lua`, `dev/disasm.py`, `dev/hum_variants.py` | banc d'essai hors jeu, lecture du code Java du jeu, mesures des sons |
| `pz_where.py` | « Où le trouver » : listes de butin → pièces → villes, rues, coordonnées |
| `loot_chance.py` | chance exacte par meuble (choix de la liste, catégorie de l'objet, préréglage *Apocalypse*) |
| `pz_map.py` | cartes de ce README, dessinées d'après les fichiers de carte du jeu |
| `png_tools.py` | icônes agrandies sans flou |
| `check_readme.py` | contrôle de ce README (sections, images, objets cités, butin) |

Les cinq derniers sont les outils de documentation de l'auteur (skill Claude Code `pz-mod-docs`, rangé hors
de ce dépôt dans `~/.claude/skills/pz-mod-docs/scripts/`). Le README a été relu par un agent indépendant,
puis contrôlé par `check_readme.py`.

### Tests en jeu

- Journal du jeu (`~/Zomboid/console.txt` et `~/Zomboid/Logs/`) : parties lancées avec `-debug`, où le mod
  écrit des lignes `[PlasmaSaber]` ; réglages de triche du mode debug (`~/Zomboid/Lua/CheatPanel.ini`).
- Vidéos et retours du joueur (sons, lumière).
- Résultats de chaque version : [CHANGELOG.md](CHANGELOG.md).
