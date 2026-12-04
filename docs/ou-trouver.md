# Où trouver le sabre, la cellule et les ingrédients

Chances calculées par `loot_chance.py` (outil du skill `pz-mod-docs`) sur `PSB_Loot.lua` et les fichiers de butin
du jeu 42.22.2 ; lieux et adresses par `pz_where.py`. Les commandes qui refont ces chiffres et ces cartes sont dans
[developper.md](developper.md) ; le mécanisme du butin dans [technique.md](technique.md#butin).

## Sur la carte

Le sabre est **très rare** : en général moins d'une chance sur 100 par meuble fouillé, même au bon endroit. La
cellule est plus courante. La dernière colonne donne la chance qu'**un** meuble de ce type contienne l'objet, avec
le préréglage *Apocalypse* et l'option du mod à 1.

| Objet | Où chercher (pièce, meuble) | Villes | Chance par meuble |
|---|---|---|---|
| Sabre à rayons | **comptoir des magasins de BD** (un par magasin) | Muldraugh, West Point, Louisville, loin au sud-ouest d'Irvington | ≈ 0,5 % |
| Sabre à rayons | caisses militaires rangées dans un bureau | partout : la pièce « bureau » est très courante (3 981 sur la carte), mais la liste n'y est tirée que par une caisse militaire, rare dans un bureau (lieux précis ⏳) | ≈ 0,7 % |
| Sabre à rayons | **entrepôts militaires** (étagères métalliques, caisses militaires) | Knox Boundary Camp (au nord-ouest de Valley Station), au nord et au nord-est de Valley Station, au nord-ouest de Brandenburg, à l'ouest et loin au sud-est d'Echo Creek, Louisville | ≈ 0,3 % |
| Sabre à rayons | armoire à fusils du bureau du prêteur sur gages (près du Havisham Hotel), seulement si c'est le bon modèle d'armoire | Louisville | ≈ 1,2 % |
| Sabre à rayons | **prêteurs sur gages** (comptoir, étagères, réserve) | Louisville, Rosewood, Brandenburg, Muldraugh | ≈ 0,03 à 0,1 % |
| Sabre à rayons | **laboratoires** (bureaux et autres meubles) | 13 bâtiments en tout : Louisville (5), près de l'aéroport de Louisville, Riverside, Fallas Lake, Rosewood, West Point (sous-sol), à l'est d'Irvington, et loin au sud-est d'Echo Creek un bâtiment avec un complexe souterrain | ≈ 0,4 % |
| Cellule | caisses militaires rangées dans un bureau | voir le sabre | ≈ 6 % |
| Cellule | **laboratoires** (bureaux et autres meubles) | voir le sabre | ≈ 3 % |
| Cellule | **usine de radios** et entrepôts radio (armoires à outils, autres meubles) | Louisville, West Point, près de l'aéroport de Louisville | ≈ 3 % |
| Cellule | **magasins d'électronique** : petites boîtes (≈ 3 %), comptoir (≈ 1 %) | Louisville (4), Riverside (3), Muldraugh (S Main St, au nord de la ville), West Point, Fallas Lake, Brandenburg, Ekron, près du Crossroads Mall (13 magasins) | ≈ 1 à 3 % |
| Cellule | **entrepôts militaires** (étagères métalliques, caisses militaires) | voir le sabre | ≈ 2,5 à 3 % |
| Cellule | **prêteurs sur gages** (comptoir, étagères, bureau, réserve) | voir le sabre | ≈ 0,2 à 1 % |
| Cellule | **cartons, caisses et casiers des maisons** (chambres, placards, greniers, garages, remises, salons, couloirs, garde-meubles) | partout | ≈ 0,1 à 0,4 % (mais il y en a partout ; plus dans les zones pleines de zombies, selon les options) |

Laboratoires : depuis la 0.1.6 (avant, rien n'y apparaissait, par erreur). Un laboratoire compte beaucoup de
meubles, donc beaucoup d'essais.

Une cellule trouvée hors d'un magasin n'est pas forcément pleine : le jeu lui donne parfois une charge au hasard
(4 fois sur 10). En magasin, elle est pleine.

L'option de partie **Multiplicateur de butin du sabre** (0 à 5, 1 par défaut) rend le sabre et la cellule à peu
près autant de fois plus fréquents ; à 0, ils n'apparaissent pas. Les réglages de rareté du butin de la partie
comptent aussi : *Apocalypse* met *Armes de mêlée* (le sabre) à 0,6 et *Autres* (la cellule) à 0,8.

Avec le mod Knox Visitor, la caisse K-7 du site du crash contient aussi 1 ou 2 cellules (`KV_SiteServer.lua`,
`FRIEND_CELLS`, dans le dépôt de Knox Visitor).

<img src="images/ou_trouver.png" width="700" alt="Carte du comté : 19 exemples d'endroits où chercher le sabre et la cellule, numérotés">

*Exemples : les 4 magasins de BD, l'armoire à fusils du prêteur de Louisville, des entrepôts militaires, des
prêteurs sur gages, l'usine de radios et des laboratoires (celui de West Point est sur le plan de la ville). Les 13
magasins d'électronique et les maisons ne sont pas marqués ; les adresses sont dans le tableau plus bas.*

| Muldraugh | West Point |
|---|---|
| <img src="images/carte_muldraugh.png" width="360" alt="Plan de Muldraugh, Perrine St : 1 magasin de BD, 2 prêteur sur gages"> | <img src="images/carte_west_point.png" width="360" alt="Plan de West Point : 1 magasin de BD sur 6th St, 2 magasin d'électronique sur 5th St, 3 entrepôt radio, 4 laboratoire en sous-sol sur 6th St"> |

La carte du jeu (touche M) n'affiche pas de coordonnées : repérez-vous à la ville et à la rue (option *Nom des
rues* de la carte). Les coordonnées servent en mode debug (téléportation) ou à un administrateur.

## Les adresses (coordonnées x, y, étage)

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
| Entrepôt militaire (sous-sol) | loin au sud-est d'Echo Creek | | 5546, 12468, -16 |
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
| **Laboratoire** (sabre, cellule) | Louisville | Dancer St (près du Grand Ohio Mall) ; 2nd St ; W Liberty St ; Geoffrey R. Rogers St | 13593, 1706, 3 · 12421, 1755, 0 · 12545, 1637, 0 · 12380, 2290, 1 |
| Laboratoire | Louisville, près de l'hôpital St. Peregrin (à l'ouest de l'usine de radios) | | 12401, 3700, 0 |
| Laboratoire | près de l'aéroport de Louisville | Midfield Access Road | 15397, 3142, 0 |
| Laboratoire | West Point (sous-sol) | 6th St | 11801, 6804, -1 |
| Laboratoire | Riverside | Idrone Lane | 6489, 5452, 2 |
| Laboratoire | Fallas Lake | Victoria St | 7148, 8221, 1 |
| Laboratoire | Rosewood | Frederick Lane | 8362, 11614, 0 |
| Laboratoire | à l'est d'Irvington | | 3802, 14694, 0 |
| Laboratoire | loin au sud-est d'Echo Creek : bâtiment en surface et complexe souterrain | | 5547, 12473, 0 · 5569, 12433, -17 |

## Le fabriquer

Les deux recettes sont **connues dès le départ** (pas de livre ni de magazine : `NeedToBeLearn` absent,
`CraftRecipe.Load`). Elles se font en main, dans la fenêtre d'artisanat, catégorie *Électricité*. Il faut un
**tournevis**, qui est gardé (il peut s'user un peu) : *Tournevis*, *Tournevis improvisé*, *Outil multifonction* ou
*Couteau suisse* (objets du jeu qui ont le tag `base:screwdriver`).

| Recette | Compétence | Ingrédients | Résultat |
|---|---|---|---|
| *Assembler un sabre à rayons* | Électricité 5 | 1 *Tuyau en métal*, 1 *Ampoule*, 1 *Amplificateur* (pas cassé), 2 *Fil électrique*, 10 *Pièces électroniques* | un sabre **sans cellule** (+40 XP Électricité) |
| *Fabriquer une cellule de sabre à rayons* | Électricité 3 | 4 *Pile* (même vides), 1 *Fil électrique*, 3 *Pièces électroniques* | une cellule **chargée à 25 %** (+10 XP Électricité) |

Où trouver les ingrédients :

| Ingrédient | Où le trouver |
|---|---|
| *Tuyau en métal* | quincailleries (rayon métal), ateliers de métallerie, garages des maisons |
| *Ampoule* (l'ampoule blanche ordinaire, depuis la 0.2.4) | étagères métalliques des placards, caisses de mécanicien des garages et des remises, réserves des stations-service, étagères des toilettes (produits d'entretien) ; en *Boîte d'ampoules* (6 ampoules) dans les magasins d'électronique et au rayon ampoules des Gigamart |
| *Amplificateur* (le plus dur) | étagères métalliques des magasins d'électronique, caisses d'ingénieur des maisons, ou démonter un *Haut-parleur* avec un tournevis |
| *Fil électrique* | entrepôts militaires, cartons d'électronique des maisons, garages de mécanicien, magasins de pièces auto |
| *Pièces électroniques* | démonter des appareils (lampes de poche, appareils photo, lecteurs CD, télécommandes…) avec un tournevis ; labos des écoles ; magasins d'électronique |
| *Pile* | magasins d'électronique (en *Boîte de piles* : 12 piles), postes de sécurité, placards |

Un **magasin d'électronique** réunit presque tout : amplificateur, boîtes d'ampoules, pièces électroniques, piles et
cellules toutes faites. Il y en a 13 : Louisville (4), Riverside (3), Muldraugh, West Point, Fallas Lake,
Brandenburg, Ekron et près du Crossroads Mall.

## Le chargeur de batterie

Le *Chargeur de batterie* du jeu se trouve surtout dans les **magasins de pièces auto**, les garages de mécanicien,
les stations-service, les garages des maisons, les armoires à outils, et sur le plateau des dépanneuses et des
camions de pompiers ou de l'armée (pas dans les quincailleries).
