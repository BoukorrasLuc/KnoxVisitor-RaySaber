# Knox Ray Saber — mod Project Zomboid (Build 42)

![Affiche du mod Knox Ray Saber : le sabre allumé, poignée d'acier et de caoutchouc noir, lame blanc chaud](docs/images/affiche.png)

Un sabre à rayons des couvertures pulp des années 50, à lame d'énergie blanc chaud ; sa poignée d'acier usé ressemble à une vieille lampe torche. Allumé, la chair morte se défait à son contact :
**un coup de lame allumée tue un zombie** (option de partie, activée par défaut), et la lame éclaire autour
de toi ; éteint, ce n'est qu'une poignée en métal. Il fonctionne avec une **cellule** qu'on insère dans la poignée
et qu'on recharge sur le **chargeur de batterie** du jeu.

Dans l'histoire de la [série Knox Visitor](#la-série-knox-visitor), c'est le sabre à rayons des bricoleurs ; les visiteurs
de Knox Visitor (mod facultatif) portent le vrai, la Lame du Visiteur.

Version **0.2.5** · jeu **42.22.2** · solo (multijoueur : prévu mais **jamais testé**, voir
[Multijoueur](#multijoueur) ; la 0.2.5 corrige le sabre allumé que les autres joueurs voyaient sans lame).
L'état des tests en jeu de chaque version est dans [CHANGELOG.md](CHANGELOG.md).

> **Nouveau en 0.2.4** : la **cellule** prend le style du sabre (choix du joueur du 02/12/2026, version A « verre
> ambré ») : corps d'acier usé, bagues de caoutchouc noir, borne de laiton et une fenêtre de verre ambré qui luit
> à peine en blanc chaud, au lieu de la fenêtre bleu vif. Nouvelle icône, nouvelle texture 3D. La recette du sabre
> demande maintenant une **ampoule ordinaire** (blanche, comme la lame) au lieu d'une ampoule bleue : on en trouve
> dans les placards, les garages et les stations-service. ⏳ Pas encore vu en jeu.
>
> **En 0.2.1** : nouvelle peinture, dans l'esprit du jeu (choix du joueur du 01/12/2026, version A) :
> poignée d'acier rayé, manchon de caoutchouc noir usé, bague de laiton terni, bouton rouge sombre, et une lame
> **blanc chaud** au lieu de bleue. Nouveau modèle 3D (plus léger), nouvelle texture peinte, nouvelle icône. Les
> noms et la prise en main ne changent pas. ⏳ Pas encore vu en jeu.
>
> Toujours en 0.2.1 : **lâché ou posé au sol allumé, le sabre reste allumé** et sa lame éclaire un peu autour de
> lui, la nuit (petite lueur blanc chaud). Sa cellule s'use au sol comme en main : ce qui a été usé est retiré
> quand on le ramasse. ⏳ Pas encore vu en jeu.
>
> **En 0.2.3** : les textes suivent l'histoire de la série. L'infobulle du sabre dit d'où il vient (« Monté à la
> maison, comme les sabres à rayons des couvertures de revues des années 50 ») et qu'allumé, la chair morte se
> défait à son contact. En français, les messages du sabre vouvoient le joueur, comme le jeu. ⏳ Pas encore vu en jeu.
>
> **En 0.2.2** : dans la liste des mods, sur la page d'options de la partie et dans Options > Mods, le mod s'appelle **Knox Ray Saber**, pour coller à la série Knox Visitor. Les objets gardent leur nom (« Sabre à rayons »). ⏳ Pas encore vu en jeu.
>
> **En 0.2.0** : le mod s'appelle **Ray Saber** (« Sabre à rayons » en français ; avant : Plasma
> Saber, « Sabre à plasma »). Seuls les noms affichés changent : le Mod ID `PlasmaSaber` et les noms internes
> des objets restent, donc une partie existante garde ses sabres, ses cellules et ses options. ⏳ Pas encore
> vérifié en jeu.
>
> **En 0.1.7** : un coup de lame allumée tue le zombie touché, quelle que soit sa santé (option
> « Un coup de lame allumée tue un zombie », activée par défaut). Éteint, le sabre reste faible. ⏳ Pas
> encore vérifié en jeu.
>
> **En 0.1.6** : la cellule se recharge vraiment sur le chargeur (6 heures de jeu pour une charge
> complète), et le sabre comme la cellule se trouvent aussi dans les **laboratoires**. Les cellules des
> versions précédentes gardent leur charge. ⏳ Pas encore vérifié en jeu.

## Aperçu

| | Objet | Ce que c'est |
|---|---|---|
| <img src="docs/images/icone_sabre.png" width="64" alt="Icône du sabre à rayons"> | **Sabre à rayons** | arme à deux mains (*Armes tranchantes longues*) : allumé, un coup tue un zombie (option). Il est livré **sans cellule**. |
| <img src="docs/images/icone_cellule_sabre.png" width="64" alt="Icône de la cellule de sabre à rayons"> | **Cellule de sabre à rayons** | la « pile » du sabre. Sa charge s'affiche en % dans les menus. |

Noms internes (pour les commandes d'administrateur) : `PlasmaSaber.PlasmaSaber` et `PlasmaSaber.SaberCell`.

![Le sabre éteint vu de côté, de dessus et de trois quarts : poignée d'acier rayé, manchon de caoutchouc noir, bague de laiton, bouton rouge sombre](docs/images/rendu_sabre_eteint.png)
*Sabre éteint : la poignée seule, peinture de la 0.2.1 (modèle 3D du mod, rendu sans le jeu par `preview_model.py`, agrandi : elle est plus courte que la lame).*

![Le sabre allumé vu de côté, de dessus et de trois quarts : la même poignée avec une longue lame blanc chaud](docs/images/rendu_sabre_allume.png)
*Sabre allumé : la lame blanc chaud apparaît (rendu sans le jeu, éclairé comme un objet ; pas encore de capture en jeu). L'affiche montre la lame comme une lumière.*

## La série Knox Visitor

Dans les années 50, les revues pulp et la télé pour enfants promettaient des pistolets à rayons, des sabres à rayons et l'énergie sans fin. Des bricoleurs en ont monté des copies qui marchent à moitié. Le 4 juillet 1993 au soir, quelque chose est tombé dans le comté de Knox avec les vrais. La série compte **cinq mods** ; chacun marche seul.

Les vrais objets, faits par les visiteurs, sont dans le mod **Knox Visitor** ([fb1cc8d3/KnoxVisitor](https://github.com/fb1cc8d3/KnoxVisitor)), au site du crash : ils ne s'usent pas et se rechargent seuls. Les copies humaines n'ont pas été faites d'après eux : des bricoleurs les ont montées d'après les mêmes promesses des années 50, bien avant le 4 juillet 1993. Elles demandent des cellules et s'usent.

| La promesse des années 50 | Le vrai objet, fait par les visiteurs (Knox Visitor) | La version humaine | Mod (dépôt) | Comment l'obtenir |
|---|---|---|---|---|
| le pistolet à rayons (revue pulp de 1954, télé pour enfants) | **Rayon du Visiteur** | **Pistolet à rayons rétro**, à l'émail rouge passé | **Knox Retro Ray Gun** ([fb1cc8d3/KnoxVisitor-RayGun](https://github.com/fb1cc8d3/KnoxVisitor-RayGun)) | à trouver ou à fabriquer ; marche avec des cellules d'énergie fabriquées avec une pile ou une batterie de voiture |
| le sabre à rayons (couvertures pulp) | **Lame du Visiteur** | **Sabre à rayons**, à lame blanc chaud | **Knox Ray Saber** ([fb1cc8d3/KnoxVisitor-RaySaber](https://github.com/fb1cc8d3/KnoxVisitor-RaySaber)) | à trouver ou à fabriquer ; marche avec une cellule rechargée sur le chargeur de batterie du jeu |
| l'énergie sans fin (revue de bricolage) | **Cœur du Visiteur**, un seul par monde | **Générateur à rayons**, rouge et chrome | **Knox Ray Generator** ([fb1cc8d3/KnoxVisitor-RayGenerator](https://github.com/fb1cc8d3/KnoxVisitor-RayGenerator)) | à fabriquer (recette apprise dans une revue rare, ou d'office à Électricité 8) ; marche avec des cellules à rayons |
| — | — | **Parachute** | **Knox Parachute** ([fb1cc8d3/KnoxParachute](https://github.com/fb1cc8d3/KnoxParachute)) | à coudre, ou à trouver dans les surplus de l'armée |

**Ce mod fait le sabre à rayons des bricoleurs** : le Sabre à rayons, monté d'après ceux des couvertures
pulp des années 50, à lame blanc chaud et à cellule. Les visiteurs de Knox Visitor portent le vrai : la Lame du
Visiteur, une poignée de métal terne à lame vert pâle, qui ne se trouve qu'au site du crash.

Dans la liste des mods du jeu, les trois copies s'appellent « Knox Retro Ray Gun », « Knox Ray Saber » et « Knox Ray Generator » (depuis le 01/12/2026, pour coller à la série). Leurs Mod ID ne changent pas.

**Chaque mod marche seul** : Knox Ray Saber n'a besoin d'aucun des quatre autres, et rien n'y manque sans eux.
En installer plusieurs ajoute des liens :
- **la caisse « pièce à conviction K-7 »** du site du crash de Knox Visitor donne un Rayon et une Lame du Visiteur
  **par compte** en multijoueur, directement dans l'inventaire (un de chaque par monde en solo), et **un seul Cœur
  par monde** ; elle donne aussi des cellules pour les autres mods de la série installés : 3 à 5 cellules
  d'énergie de Knox Retro Ray Gun (`RetroRayGun.EnergyCell`), 1 à 2 cellules de Knox Ray Saber (`PlasmaSaber.SaberCell` :
  le mod a changé de nom, pas ses objets), 1 à 2 cellules à rayons de Knox Ray Generator (`RayGenerator.RayCell`) ;
- **Knox Ray Generator accepte les cellules d'énergie de Knox Retro Ray Gun**, une cellule chacune (option
  `RayGunCells` de Knox Ray Generator, activée par défaut) ; il **refuse la cellule de Knox Ray Saber**, qui se
  recharge sur le chargeur de batterie du jeu : ce générateur peut alimenter le chargeur, et l'accepter en ferait
  un générateur sans fin ;
- **les papiers de l'histoire**, dans Knox Visitor, expliquent d'où viennent les copies : la revue de 1954 qui
  apprend à monter un pistolet à rayons, le jouet rouge « de l'armée » laissé chez un prêteur sur gages, les
  projecteurs XM-58 de l'armée, « copies de l'objet 57-E ».

Knox Parachute n'a pas encore de lien en jeu avec les autres mods.

⏳ Ces liens sont écrits dans Knox Visitor 0.1.0 et Ray Generator 0.1.0, mais pas encore essayés en jeu.

Le crash de la soucoupe était d'abord dans Retro Ray Gun 0.3.0 ; depuis Retro Ray Gun 0.4.0, il est dans Knox
Visitor, et Retro Ray Gun garde seulement le pistolet rouge.

## Où le trouver

### Sur la carte

Le sabre est **très rare** : en général moins d'une chance sur 100 par meuble fouillé, même au bon endroit. La
cellule est plus courante. La dernière colonne donne la chance qu'**un** meuble de ce type contienne
l'objet, avec le préréglage *Apocalypse* et l'option du mod à 1.

| Objet | Où chercher (pièce, meuble) | Villes | Chance par meuble |
|---|---|---|---|
| Sabre à rayons | **comptoir des magasins de BD** (un par magasin) | Muldraugh, West Point, Louisville, loin au sud-ouest d'Irvington | ≈ 0,5 % |
| Sabre à rayons | caisses militaires rangées dans un bureau | rares, surtout autour des bases militaires ⏳ | ≈ 0,7 % |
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

Laboratoires : depuis la 0.1.6 (avant, rien n'y apparaissait, par erreur). Un laboratoire compte beaucoup
de meubles, donc beaucoup d'essais.

Une cellule trouvée hors d'un magasin n'est pas forcément pleine : le jeu lui donne parfois une charge au
hasard (4 fois sur 10). En magasin, elle est pleine.

L'option de partie **Multiplicateur de butin du sabre** (0 à 5, 1 par défaut) rend le sabre et la cellule
à peu près autant de fois plus fréquents ; à 0, ils n'apparaissent pas. Les réglages de rareté du butin de
la partie comptent aussi : *Apocalypse* met *Armes de mêlée* (le sabre) à 0,6 et *Autres* (la cellule) à 0,8.

![Carte du comté : 19 exemples d'endroits où chercher le sabre et la cellule, numérotés](docs/images/ou_trouver.png)
*Exemples : les 4 magasins de BD, l'armoire à fusils du prêteur de Louisville, des entrepôts militaires, des
prêteurs sur gages, l'usine de radios et des laboratoires (celui de West Point est sur le plan de la ville).
Les 13 magasins d'électronique et les maisons ne sont pas marqués ; les adresses sont dans le tableau dépliable
plus bas.*

| Muldraugh | West Point |
|---|---|
| ![Plan de Muldraugh, Perrine St : 1 magasin de BD, 2 prêteur sur gages](docs/images/carte_muldraugh.png) | ![Plan de West Point : 1 magasin de BD sur 6th St, 2 magasin d'électronique sur 5th St, 3 entrepôt radio, 4 laboratoire en sous-sol sur 6th St](docs/images/carte_west_point.png) |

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

</details>

### Le fabriquer

Les deux recettes sont **connues dès le départ** (pas de livre ni de magazine). Elles se font en main,
dans la fenêtre d'artisanat, catégorie *Électricité*. Il faut un **tournevis**, qui est gardé (il peut
s'user un peu) : *Tournevis*, *Tournevis improvisé*, *Outil multifonction* ou *Couteau suisse*.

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

Un **magasin d'électronique** réunit presque tout : amplificateur, boîtes d'ampoules, pièces électroniques,
piles et cellules toutes faites. Il y en a 13 : Louisville (4), Riverside (3), Muldraugh, West Point, Fallas
Lake, Brandenburg, Ekron et près du Crossroads Mall.

## Installer

Le mod n'est pas encore sur le Workshop : il se partage en fichier zip (dossier `PlasmaSaber` + mode
d'emploi `LISEZ-MOI.txt`).

1. Ferme le jeu et copie le dossier `PlasmaSaber` dans le dossier des mods :
   `C:\Users\<ton nom>\Zomboid\mods\` sous Windows, `~/Zomboid/mods/` sous Mac et Linux. Tu dois obtenir
   `Zomboid/mods/PlasmaSaber/42/mod.info`.
2. Lance le jeu : menu principal > *Mods*, coche **Knox Ray Saber**.
3. Crée une nouvelle partie, ou active le mod pour ta partie en la chargeant.

## Compatibilité

- **Jeu** : Build 42, version 42.22 ou plus récente ; testé en 42.22.2.
- **Mod ID** : `PlasmaSaber`. Pas encore publié sur le Workshop (pas de Workshop ID).
- **Solo** : testé. **Multijoueur** : prévu, jamais testé : voir [Multijoueur](#multijoueur). Le serveur et
  chaque joueur doivent avoir le mod.
- **Partie d'avant la 0.2.0** (mod encore appelé Plasma Saber) : rien à faire. Le Mod ID `PlasmaSaber`, les
  noms internes des objets et des options ne changent pas : la partie garde ses sabres, ses cellules et ses
  réglages ; seuls les noms affichés deviennent *Sabre à rayons* et *Cellule de sabre à rayons* (⏳ pas testé).
- **Partie d'avant la 0.1.7** : elle reçoit l'option « Un coup de lame allumée tue un zombie » activée (le
  jeu donne leur valeur par défaut aux options absentes de la sauvegarde, ⏳ pas testé).
- **Autres mods** : testé avec le Retro Ray Gun (même auteur), sans conflit. Fait pour aller avec Knox Visitor,
  facultatif (⏳ jamais testés ensemble). Le mod ajoute des objets aux
  listes de butin du jeu sans en retirer, et passe la main au jeu pour tous les autres objets du menu
  *Allumer / Éteindre*.
- **Ce que le mod change dans le jeu de base** : aucun fichier remplacé. Deux fonctions du jeu sont
  enveloppées, et rappellent toujours la version du jeu : `ISInventoryPaneContextMenu.onActivateItem` (menu
  *Allumer / Éteindre*, seulement pour le sabre) et `ISConnectCarBatteryToChargerAction:complete` (brancher
  une batterie sur le chargeur : le mod convertit d'abord une ancienne cellule).

## Langues

| Langue | Code | Fichiers |
|---|---|---|
| Anglais | EN | `media/lua/shared/Translate/EN/` (`ContextMenu`, `IG_UI`, `ItemName`, `Recipes`, `Sandbox`, `Tooltip`, `UI`) |
| Français | FR | `media/lua/shared/Translate/FR/` (mêmes fichiers) |
| Espagnol | ES, ES_MX, ES_CL | `media/lua/shared/Translate/ES/`, copié tel quel dans `ES_MX/` et `ES_CL/` ; plus `Mod.json` |
| Portugais du Brésil | PTBR | `media/lua/shared/Translate/PTBR/` ; plus `Mod.json` |
| Russe | RU | `media/lua/shared/Translate/RU/` ; plus `Mod.json` |
| Chinois simplifié | CN | `media/lua/shared/Translate/CN/` ; plus `Mod.json` |

Les traductions espagnole, portugaise, russe et chinoise sont **faites par IA, corrections bienvenues** (en
commentaire sur la page Workshop). Le jeu affiche le mod dans sa langue ; une phrase qui manque reste en anglais.
Vérifié dans le code du jeu 42.22.2 (détails dans « Sources et outils ») :
- l'espagnol du Mexique et du Chili (`ES_MX`, `ES_CL`) ne reprend pas `ES` tout seul : sans la copie, ces joueurs
  verraient l'anglais ;
- `Mod.json` traduit la description dans la liste des mods ; le nom reste « Knox Ray Saber » ;
- le jeu prend lui-même ses polices russe et chinoise ; sa police chinoise n'a pas tous les caractères simplifiés :
  certains ne s'affichent pas, dans le mod comme dans les textes du jeu (⏳ à voir en jeu) ;
- contrôle : `python3 -I -B ~/.claude/skills/pz-mod-docs/scripts/check_translations.py . --game "<dossier Java du jeu>"`.

## Dans le jeu

1. **Insérer une cellule** : clic droit sur le sabre (dans l'inventaire) > *Insérer une cellule* > choisis
   la cellule ; chacune est affichée avec sa charge. Sans cellule sur toi, l'option est grisée.
2. **Allumer** : prends le sabre en main, clic droit dessus > *Allumer*, ou la touche **ù** (clavier
   AZERTY ; `'` en QWERTY ; joueur 1 en écran partagé), réglable dans *OPTIONS > MODS > Knox Ray Saber*. Un message
   « Cellule : 87 % » s'affiche, la lame apparaît et éclaire autour de toi. Sans cellule ou cellule vide :
   grésillement et message « Pas de cellule » / « Cellule vide ».
3. **Se battre** : allumé, **un coup de lame tue le zombie touché**, quelle que soit sa santé (jusqu'à 3
   zombies par coup). C'est l'option « Un coup de lame allumée tue un zombie », activée par défaut ;
   désactivée, la lame allumée fait ses dégâts normaux (tableau ci-dessous). Éteint, le sabre ne fait que de
   petits dégâts. Chaque zombie touché retire **0,5 %** de charge ; un coup qui en touche 3 retire donc 1,5 %.
   Le coup qui vide la cellule tue encore, puis la lame s'éteint. Lame allumée, la cellule se vide aussi
   toute seule en **240 minutes de jeu** (15 minutes réelles avec la durée de journée par défaut). À 10 % :
   message « Cellule faible ». À 0 % : « Cellule épuisée » et la lame s'éteint.
4. **Éteindre** : clic droit > *Éteindre*, ou la même touche. La lame s'éteint aussi toute seule quand tu
   ranges le sabre (sac, ceinture, dos), quand tu ramasses un sabre allumé, et quand tu retires la cellule.
5. **Le poser allumé** (depuis la 0.2.1) : *Lâcher* ou *Placer* le sabre allumé, tenu en main : il reste allumé
   au sol, avec sa lame, et éclaire un peu autour de lui (lueur blanc chaud, faible, rayon 2 cases : elle se voit
   surtout la nuit). Les autres joueurs la voient aussi. Sa cellule s'use au sol au **même rythme qu'en main**
   (240 minutes de jeu pour une cellule pleine) : quand la charge est épuisée, la lueur s'éteint. En le
   ramassant, la lame s'éteint et la charge usée au sol est retirée de la cellule ; le menu *Retirer la cellule*
   affiche déjà la bonne charge.
6. **Retirer la cellule** : clic droit sur le sabre > *Retirer la cellule (87 %)* : elle revient dans ton
   inventaire avec sa charge.
7. **Recharger la cellule** sur le chargeur de batterie du jeu :
   1. trouve un *Chargeur de batterie* : surtout dans les **magasins de pièces auto**, les garages de
      mécanicien, les stations-service, les garages des maisons, les armoires à outils, et sur le plateau des
      dépanneuses et des camions de pompiers ou de l'armée (pas dans les quincailleries) ;
   2. clic droit dessus dans l'inventaire > *Placer le chargeur de batterie* : il est posé sur ta case ;
   3. il faut du courant : un générateur à portée, ou le secteur **à l'intérieur d'une pièce** ;
   4. clic droit sur le chargeur > *Chargeur de batterie* > *Brancher une cellule de sabre à rayons* > ta
      cellule (seules les cellules pas pleines sont proposées ; tes batteries de voiture restent sous
      *Brancher une batterie de voiture*), puis *Allumer* ;
   5. pour la reprendre : *Chargeur de batterie* > *Retirer la cellule*.

   La charge monte de **1/6 par heure de jeu** (environ 17 %) : 6 heures de jeu de 0 à 100 % (22 minutes
   réelles avec la journée par défaut), 4 h 30 pour une cellule fabriquée, qui sort à 25 %. Tu peux
   rester à côté ou partir : les heures passées loin comptent aussi, s'il y a encore du courant à ton retour
   (sinon le chargeur s'éteint et ces heures ne comptent pas) (⏳ pas encore vérifié en jeu). Une cellule
   d'une version précédente du mod garde sa charge : le mod la convertit quand tu l'insères dans le sabre,
   quand tu la branches sur le chargeur, quand la zone du chargeur où elle est déjà posée se charge, ou, en
   solo, quand tu la portes en ouvrant la partie.
8. **Réparer** : clic droit sur le sabre abîmé > *Réparer Sabre à rayons* > 3 *Pièces électroniques* ou
   1 *Sabre à rayons*, avec Électricité 4. La réparation peut rater (l'info-bulle donne la chance de succès).
   Réparer avec un autre sabre **détruit** ce sabre, et la cellule qui est dedans : retire-la d'abord. Un sabre
   **cassé** ne se répare plus (règle du jeu).

| | Éteint | Allumé | Katana du jeu, pour comparer |
|---|---|---|---|
| Un coup sur un zombie | le blesse un peu | **le tue** (option, activée par défaut) | dégâts normaux |
| Dégâts | 0,2 – 0,4 | **7 – 10** (× option *Multiplicateur de dégâts* ; contre un zombie, seulement si l'option est désactivée) | 8 |
| Chance de critique | 5 % | **40 %** | 35 % |
| Dégâts aux portes / aux arbres | 1 / 0 | 15 / 10 | 8 / 1 |
| Dégâts des coups critiques | × 4 | × 4 | × 6 |
| Solidité | 20, s'use 1 coup sur 40 | 20, s'use 1 coup sur 40 | 10, s'use 1 coup sur 15 |
| Sons | ceux du tuyau en plomb | mouvement, coups, coups au sol : sons de lame du mod (le reste : tuyau en plomb) | |
| Lumière | non | en main : oui, rayon 5 (lumière du jeu) ; posé au sol : petite lueur, rayon 2 (0.2.1) | |

Dans les deux états : arme à deux mains (*Armes tranchantes longues*), jusqu'à 3 cibles par coup, poids 1,2,
s'accroche comme un couteau.

**Options de partie** (page *Sabre à rayons*, à la création de la partie) :

| Option | Défaut | Bornes | Effet |
|---|---|---|---|
| *Un coup de lame allumée tue un zombie* | activée | — | un coup porté lame allumée tue le zombie touché, quelle que soit sa santé ; désactivée : dégâts normaux. Une partie d'avant la 0.1.7 la reçoit activée (⏳ pas testé) |
| *Durée d'une cellule (minutes de jeu)* | 240 | 10 – 10 000 | |
| *Charge utilisée par coup (%)* | 0,5 | 0 – 10 | |
| *Multiplicateur de dégâts du sabre* | 1 | 0,25 – 3 | dégâts de la lame allumée ; avec l'option du dessus, ne change rien contre les zombies |
| *Multiplicateur de butin du sabre* | 1 | 0 – 5 | |

**Options du joueur** (*OPTIONS > MODS > Sabre à rayons*) : la touche *Allumer / éteindre le sabre*
(ù par défaut) et le *Volume du bourdonnement de la lame* (100 = normal, 0 = coupé, jusqu'à 300 ; ne change
que ce que tu entends).

## Comment ça marche

En une phrase : le sabre est une arme « allumable » du jeu ; le mod garde la charge de la cellule dans le
sabre, la fait baisser quand la lame est allumée, change le modèle 3D, les dégâts et les sons selon que
la lame est allumée ou non, et descend à presque rien la santé d'un zombie touché lame allumée, juste avant
que le jeu retire les dégâts : le jeu le tue alors lui-même.

- **Allumé / éteint.** Le sabre a `ActivatedItem = true` dans son script : le jeu lui donne le menu
  *Allumer / Éteindre* et, allumé en main, une lumière (portée 5, force 0,8 ; couleur blanc chaud fixée par
  le jeu). Le mod remplace ce menu pour le sabre afin de vérifier la cellule (vérifié :
  `ISInventoryPaneContextMenu.onActivateItem`, `IsoGameCharacter$TorchInfo`, 42.22.2 ; lumière vérifiée en
  jeu, v0.1.3).
- **Modèle, dégâts, sons.** `applyState` (`PSB_Core.lua`) change le modèle 3D (`setWeaponSprite` : poignée
  seule ou poignée + lame), les dégâts, le critique, les dégâts aux portes et aux arbres et les sons de coup
  (y compris le coup porté à un zombie au sol, depuis la 0.1.6). En multijoueur, chaque joueur refait aussi le
  modèle du sabre que tient un autre joueur (0.2.5, voir [Multijoueur](#multijoueur)).
  Le modèle et l'état allumé sont sauvegardés (vérifié : `HandWeapon.save`, `InventoryItem.save` ; vérifié en
  jeu, v0.1.2 : une partie quittée sabre allumé le retrouve allumé).
- **Prise en main.** Le modèle est construit dans le repère du katana du jeu (`Katana.x`) et reprend ses
  points d'attache : le sabre se tient et frappe comme un katana (vérifié en jeu, v0.1.0).
- **Sabre allumé posé au sol** (0.2.1, ⏳ pas encore vu en jeu).
  1. Le jeu éteint ce qu'on lâche ou qu'on pose. *Lâcher* et *Placer* un objet tenu passent par l'action
     `ISUnequipAction`, avec la raison `"drop"` ou `"place"` (`ISInventoryPaneContextMenu.dropItem`,
     `ISPlace3DItemCursor.lua`). Son `start()` éteint tout objet allumé, avec le son et l'envoi au serveur ; son
     `complete()` éteint toute arme qui s'allume (vérifié : `ISUnequipAction.lua`, 42.22.2). Avant la 0.2.1, le
     mod éteignait aussi lui-même un sabre allumé qui quittait les mains (`PSB_Client.lua`).
  2. Le jeu n'éclaire pas avec un objet posé. La lumière d'un objet allumé ne vient que des mains et des objets
     accrochés au personnage (vérifié : `IsoPlayer.getActiveLightItem`, `getTorchStrength`,
     `IsoGameCharacter$TorchInfo`). Un objet au sol ne fait que des mises à jour de chaleur, de pluie et de
     liquides (vérifié : `IsoWorldInventoryObject.update`, `InventoryItem.shouldUpdateInWorld`).
  3. Ce que fait le mod. `PSB_Drop.lua` (fichier partagé) garde la lame allumée pour le sabre tenu en main et ces
     deux raisons seulement. Dans `start()`, il refait ce que fait le jeu (texte de l'action, barre à zéro) sans
     éteindre. Après le `complete()` du jeu, il rallume la lame, met le modèle à lame et note l'heure de jeu dans
     le sabre (`modData.PSB_ground`). Sur un serveur, le jeu n'appelle que `complete()` d'une action
     (`serverStart`, puis `complete` : vérifié dans `NetTimedAction.start`, `perform`) : c'est là que l'heure est
     notée, là où le jeu décide.
  4. L'état allumé, le modèle et l'heure voyagent avec l'objet posé (vérifié : `InventoryItem.save` / `load`
     écrivent `activated` ; `HandWeapon.save`). Pour une arme sans `WorldStaticModel`, le modèle posé est le
     modèle de l'arme (vérifié : `HandWeapon.getStaticModel`) : le sabre posé allumé garde sa lame.
  5. La lueur, chez chaque joueur (`PSB_GroundGlow.lua`). Une fois par seconde, le mod regarde les cases à
     12 cases au plus autour du joueur, au même étage. Pour chaque sabre posé allumé, avec une heure de pose et
     une charge estimée au-dessus de 0, il ajoute une petite lumière blanc chaud de rayon 2 sur sa case :
     `IsoLightSource` et `getCell():addLamppost()`, comme les éclairs de Knox Visitor (`KV_ClientFX.lua`). Il y
     en a 6 au plus, les plus proches. Une lumière est retirée (`removeLamppost`) quand le sabre est ramassé,
     éteint ou vide, trop loin, ou que sa case n'est plus chargée. Ces lumières ne sont gardées qu'en mémoire
     (vérifié : `IsoCell.addLamppost`, liste `lamppostPositions` jamais sauvegardée).
  6. La charge. Chaque joueur calcule ce qui reste sans rien envoyer : la charge de la cellule, moins les
     minutes passées au sol divisées par la durée d'une cellule (`PlasmaSaber.currentCharge`). Le temps de jeu
     est le même pour tous. Le mod ne retire vraiment la charge que là où le jeu décide (solo, serveur) :
     - à la minute de jeu qui suit le ramassage, pour un sabre dans l'inventaire d'un joueur ;
     - plus tôt si on frappe ou si on retire la cellule.

     L'heure est alors effacée, et la lame s'éteint si la cellule est vide (`PlasmaSaber.settleGround`). Un
     sabre ramassé allumé, rangé dans l'inventaire, est éteint par le joueur, comme un sabre rangé.
  7. Un sabre tombé sans *Lâcher* ni *Placer* (par exemple à la mort du personnage) n'a pas d'heure de pose : il
     n'éclaire pas. En solo, le mod l'éteint ; en multijoueur, il garde son modèle à lame jusqu'au ramassage.
  8. Banc d'essai : `dev/test_sol.lua` (15 scénarios en solo, chez un joueur et sur un serveur ; 20 depuis la
     0.2.5, avec le multijoueur). 37 versions cassées exprès du code du mod (`--mutations`) le font toutes échouer.
- **Modèle 3D, texture et icône** (refaits en 0.2.1, ⏳ pas encore vus en jeu).
  1. `make_model.py` construit la poignée (`Saber.x`) et la poignée avec sa lame (`SaberLit.x`) dans le même
     repère qu'avant, avec les mêmes pièces aux mêmes endroits : les points d'attache de `PSB_Models.txt`
     (`Bip01_Prop2`, `world`) restent bons (vérifié : même boîte autour de chaque modèle, au dixième de
     millimètre près).
  2. Avant la 0.2.1, la texture était une palette : chaque couleur dépendait seulement de l'orientation de la
     face. Maintenant, chaque pièce a sa propre place dans la texture, à l'échelle (`texkit.py`, 330 pixels par
     mètre pour la poignée dans une texture de 128 x 128), et elle est peinte pixel par pixel : acier rayé,
     caoutchouc usé aux nervures peintes, laiton terni, crasse dans les creux (occlusion ambiante), grain.
  3. La lame est une lumière : cœur clair et chaud, halo pâle, jamais de blanc pur. En jeu, la texture d'un
     modèle est éclairée par la scène (elle n'émet pas de lumière) : c'est la lumière du jeu, tenue en main, qui
     éclaire autour (voir « Allumé / éteint »).
  4. Maillage allégé : 508 triangles éteint et 688 allumé, au lieu de 2 016 et 2 304 (12 côtés au lieu de 16,
     faces cachées retirées ; les neuf bagues noires de moins de 2 mm de relief deviennent un manchon de
     caoutchouc aux nervures peintes). Les armes du jeu en ont le plus souvent de 80 à 558, et 936 au plus.
  5. L'icône est dessinée en pixel art à partir du modèle allumé (`icone.py`) : 3 ou 4 tons par matière pris
     dans la texture, contour sombre de 1 pixel, pas de pixel à moitié transparent. `icon.png` (64 x 64, l'image
     du mod dans le menu Mods) est cette icône agrandie deux fois, sans flou.
  6. Chaque image est mesurée par `pz_style.py` (skill `pz-mod-docs`), qui la compare aux fichiers du jeu
     42.22.2 (couleurs, pixels fluo, blanc pur, grain, aplats) : le sabre allumé au sol passe de 80 à 99 sur 100 ;
     toutes les mesures sont dans le [CHANGELOG](CHANGELOG.md) de la 0.2.1. La cellule n'a pas changé.
- **La cellule.** Une fois insérée, elle n'existe plus comme objet : sa charge (de 0 à 1) est gardée dans
  les données du sabre (`modData.PSB_cell`), et une cellule identique est recréée quand on la retire. Insérer
  et retirer sont des actions du Build 42 dont la fonction `complete()` fait le travail, en solo comme sur
  un serveur (modèle suivi : `ISConnectCarBatteryToChargerAction`). Vérifié en jeu, v0.1.2.
- **Un coup de lame allumée tue un zombie** (option, depuis la 0.1.7).
  1. Un zombie a jusqu'à 3,8 de santé (vérifié : `IsoZombie.resetForReuse`, 42.22.2), et le jeu réduit
     encore les dégâts d'un coup avant de les retirer (`IsoGameCharacter.processHitDamage`,
     `CombatManager.applyGlobalDamageReductionMultipliers`) : même 7 à 10 de dégâts ne tuent pas toujours.
  2. `OnWeaponHitCharacter` arrive avant que le jeu retire les dégâts (vérifié : `IsoGameCharacter.Hit`,
     puis `processHitDamage`, qui ne lit pas la santé, et `hitConsequences`). Si l'arme est le sabre **allumé**
     (`isActivated()`) **avec de la charge** (depuis la 0.2.5 : `PlasmaSaber.currentCharge`, temps passé allumé au
     sol compris) et la cible un zombie vivant, le mod note sa santé et la met à 0,0001 (`setHealth`).
     Le jeu retire ensuite ses dégâts, ramène la santé à 0 et tue le zombie lui-même : compté dans les
     zombies tués, `OnZombieDead`, et en multijoueur c'est le serveur qui tue (vérifié :
     `IsoGameCharacter.applyDamage`, `IsoGameCharacter.hitConsequences`). Le mod n'appelle jamais `Kill` :
     pas de double mort.
  3. À l'image suivante (`OnTick`), un zombie encore vivant avec la santé laissée par le mod est un coup
     dont le jeu a ignoré les dégâts (zombie invulnérable, par exemple : `CombatManager.applyDamage`) : le
     mod lui rend sa santé. La santé est un nombre à virgule du jeu (float) : 0,0001 revient en Lua comme
     0,0000999…, d'où une petite marge.
  4. Le coup mortel est posé **avant** la consommation du coup : le coup qui vide la cellule et éteint la
     lame tue encore.
  5. Banc d'essai : `dev/test_saber.lua` (santé 0,5 à 3,8, dégâts minuscules, 3 zombies d'un coup, coup
     ignoré, dernier coup de la cellule, sabre éteint, autre arme, joueur touché, côté joueur du
     multijoueur, option désactivée). ⏳ pas encore testé en jeu.
- **Consommation.** Chaque minute de jeu (`EveryOneMinute`), une lame allumée et tenue en main perd
  1/240 de charge ; chaque personnage touché (`OnWeaponHitCharacter`, déclenché une fois par cible) en
  retire 0,5 %. Vérifié en jeu, v0.1.1 et v0.1.2.
- **Chargeur de batterie.** Son menu propose les objets qui ont le tag `base:carbattery` et ne sont pas
  pleins : la cellule a ce tag. À chaque image, `IsoCarBatteryCharger.update` calcule la nouvelle charge
  (1/6 par heure de jeu, depuis sa dernière mise à jour) puis l'arrondit **vers le bas** en nombre entier
  d'« utilisations » (au plus 1 / `UseDelta`). Jusqu'à la 0.1.5, la cellule n'en avait que 200 : à 60
  images/s avec la journée de 1 h 30, le gain d'une image valait 0,0025 utilisation, ramené à 0 par
  l'arrondi : la cellule ne se rechargeait pas tant que le joueur restait à côté. Depuis la 0.1.6 elle en
  a 10 millions (`UseDelta = 0.0000001`) : 123 utilisations par image, l'arrondi ne coûte presque rien (le banc d'essai
  simule une heure de charge depuis 25 % : 41,60 % au lieu de 41,67 %). Une batterie de voiture du jeu
  (100 000 utilisations) ne se charge, elle, que jusqu'à environ 74 images/s. L'heure de la dernière mise à
  jour est sauvegardée : les heures passées loin du chargeur (zone plus chargée par le jeu) comptent au
  retour, s'il y a encore du courant à ce moment ; sinon le chargeur s'éteint et ces heures sont perdues
  (vérifié : bytecode de `IsoCarBatteryCharger.update`, `save` et `load`, 42.22.2 ; ⏳ pas encore testé en
  jeu).
- **Le menu du chargeur** (0.1.8). Le jeu range la cellule sous *Brancher une batterie de voiture* et propose
  *Retirer la batterie* (`ISWorldObjectContextMenu.handleCarBatteryCharger`). Après le jeu (événement
  `OnFillWorldObjectContextMenu`), le mod renomme ces choix pour la cellule (*Brancher une cellule de sabre à
  rayons*, *Retirer la cellule*) ; s'il y a aussi des batteries de voiture, les cellules sortent de leur liste
  dans un choix à part. Les actions restent celles du jeu. ⏳ à revoir en jeu.
- **Erreur du jeu au clic droit près d'un chargeur** (0.1.8). Le chargeur posé est un objet sans image propre
  (`IsoCarBatteryCharger` est créé avec un sprite nil et se dessine lui-même) ; au clic droit, le menu des
  « entités » du jeu lit `getSprite():getName()` sur chaque objet de la case (`ISEntityUI.CanOpenWindowFor`,
  `ISEntityUI.lua:342`, appelé par `ISContextEntity.lua:18`) : erreur `attempted index: getName of non-table`
  à chaque clic droit (❌ vu en jeu le 2026-11-29, 18 fois), avec ou sans ce mod. Le mod répond « non » pour un
  objet sans image avant le jeu (qui plantait de toute façon sur lui) ; rien d'autre ne change. ⏳ à revoir en
  jeu.
- **Cellules d'avant la 0.1.6.** Le jeu sauvegarde le nombre d'utilisations d'un objet, pas son
  pourcentage (vérifié : `InventoryItem.save`, `DrainableComboItem.getCurrentUsesFloat`, 42.22.2) : une
  ancienne cellule à 50 % (100 utilisations sur 200) paraîtrait vide. Le mod la reconnaît (1 à 200
  utilisations, sans la marque `PSB_v` qu'il met sur les cellules qu'il crée) et lui rend sa charge quand on
  l'insère, quand on la branche sur le chargeur (il enveloppe `ISConnectCarBatteryToChargerAction:complete`,
  et marque la cellule), quand la case d'un chargeur où elle est déjà posée est chargée (`LoadGridsquare`,
  que le jeu déclenche après avoir remis les objets de la case dans le monde et avant leur première mise à
  jour : `IsoChunk.doLoadGridsquare` ; le chargeur est dans les « objets spéciaux » de la case, gardés par
  `IsoGridSquare.save` et `load`), ou, en solo, quand le personnage la porte à l'ouverture de la partie
  (`OnGameStart`). Vérifié par le banc d'essai ; ⏳ pas en jeu.
- **Bourdonnement.** Le son `PSB_Hum` a `loop = true` : il boucle tout seul, même si c'est un fichier
  `.wav` (vérifié : `GameSoundScript.Load`, `FMODSoundEmitter$FileSound.tick` ; vérifié en jeu, v0.1.2). Son
  volume est réglé par `emitter:setVolume(id, v)`, qui ne vaut que pour ce joueur (vérifié :
  `FMODSoundEmitter.setVolume`, `FMODSoundEmitter$Sound.getVolume`). Depuis la 0.1.6, il est arrêté par
  son identifiant (`emitter:stopSound(id)`), qui prévient aussi les autres joueurs en multijoueur ; l'arrêt
  par nom ne le fait pas (vérifié : `FMODSoundEmitter.stopSound`, `sendStopSound`, 42.22.2 ; ⏳ multijoueur
  pas testé).
- **Triche « Invisible » du mode debug.** Elle coupe tous les sons du personnage :
  `CharacterSoundEmitter.playSound` renvoie 0 pour un personnage invisible. Depuis la 0.1.7, le bourdonnement
  est alors joué sur un émetteur libre du monde qui suit le joueur (`IsoWorld.getFreeEmitter`,
  `BaseSoundEmitter.setPos`, `playSoundImpl`, son local seulement) : on l'entend même en invisible. Les autres
  sons du personnage (coups dans le vide, allumage) restent coupés par la triche ⏳.
- **Butin.** `PSB_Loot.lua` ajoute le sabre et la cellule aux listes du jeu (`ProceduralDistributions`) au
  chargement (`OnPreDistributionMerge`), avec un poids multiplié par l'option de butin, puis recalcule si
  l'option de la sauvegarde est différente (`OnInitGlobalModData`). Le jeu tire chaque objet d'une liste
  séparément : un poids *p* donne environ *p* % de chances par tirage, multiplié par le réglage de rareté
  de sa catégorie (*Armes de mêlée* pour le sabre, *Autres* pour la cellule) ; la cellule, contrairement au
  sabre, gagne un bonus dans les zones pleines de zombies si l'option du jeu le prévoit (nul avec
  *Apocalypse*). Chaque meuble choisit d'abord une liste parmi plusieurs : un meuble de laboratoire tire
  `TestingLab` une fois sur trois environ (vérifié :
  `ItemPickerJava.rollProceduralItemInternal`, `doRollItemInternal`, `getActualSpawnChance`, 42.22.2 ;
  ⏳ butin pas encore vu en jeu).
- **Lua du jeu.** Le jeu utilise Kahlua, un Lua 5.1 incomplet : il n'a pas `next()`, par exemple.
  Le mod n'utilise que des fonctions présentes (vérifié : `se/krka/kahlua/stdlib/BaseLib`, `stdlib.lua`).

## Multijoueur

**État : jamais testé à plusieurs** (⏳, versions 0.2.1 à 0.2.5). Le mod est écrit pour marcher sur un serveur dédié
comme dans une partie hébergée, mais rien n'a encore été vérifié en jeu à plusieurs. Le banc `dev/test_sol.lua`
simule le côté joueur et le côté serveur (sabre posé au sol ; depuis la 0.2.5, le sabre des autres joueurs et les
contrôles du serveur). Les risques connus sont listés plus bas.

Pour les joueurs, rien ne change : tout le monde doit avoir le mod, à la même version (`modversion` dans
`mod.info`). Depuis la 0.2.5, chacun voit la lame du sabre allumé que tient un autre joueur (avant : une poignée
sans lame).

| Quoi | Qui l'exécute | Ce qui se passe à plusieurs |
|---|---|---|
| Allumer / éteindre (menu, touche) | le joueur qui tient le sabre (`client/`) | l'état allumé est envoyé au serveur, qui le relaie aux joueurs proches (`syncItemActivated`). Le jeu ne pose que l'état et joue le son : il ne change pas le modèle (vérifié : `SyncItemActivatedPacket.processServer`, `processClient`). Celui qui tient le sabre refait son modèle, ses dégâts et ses sons (`applyState`) ; le serveur refait ceux de sa copie à la minute de jeu suivante ⏳ |
| Le sabre tenu par un autre joueur (0.2.5) | chaque joueur (`client/`), pour les sabres que tiennent les autres | jusqu'à la 0.2.4, l'autre joueur voyait une poignée sans lame dans les mains de celui qui avait allumé son sabre (et la lame restait après l'extinction s'il l'avait pris déjà allumé). Depuis la 0.2.5, deux fois par seconde, chaque joueur donne au sabre tenu par un autre joueur le modèle de son état (`PlasmaSaber.watchRemote`, `PSB_Client.lua` : `getOnlinePlayers()`, puis `applyState`, qui ne refait rien tant que l'état ne change pas), comme la Lame du Visiteur de Knox Visitor. Un joueur qui arrive plus tard, ou qui revient à portée, reçoit le sabre en entier, avec l'état et le modèle de la copie du serveur, qui peut avoir une minute de retard (vérifié : `PlayerPacket.processClient` → `PlayerDataRequest` → `GameServer.sendPlayerConnected` : `EquipPacket`, `syncActivatedItems`) : le bon modèle suit en une demi-seconde. Vérifié par `dev/test_sol.lua` ⏳ |
| Un coup de lame allumée tue un zombie | le serveur et chaque joueur (`shared/`) : l'événement de coup arrive chez celui qui frappe, sur le serveur et chez les joueurs proches | le serveur applique les dégâts et tue le zombie (`die()`), puis envoie sa mort aux joueurs. Chez un joueur, le jeu ignore les dégâts d'un zombie qu'il ne contrôle pas : le mod lui rend sa santé à l'image suivante, et la mort du serveur le tue quand même (vérifié : `IsoGameCharacter.hitConsequences`, `IsoZombie.hitConsequences`, `DeadCharacterPacket.processClient`, `IsoGameCharacter.dieNetwork`). Depuis la 0.2.5, il faut aussi de la charge (`PlasmaSaber.currentCharge`) : sur le serveur, un sabre « allumé » vide ou sans cellule (client modifié : le serveur pose l'état allumé reçu après le seul contrôle `canBeActivated`) ne tue pas d'un coup et ne consomme rien. Le jeu d'un joueur normal n'allume jamais un sabre sans charge ⏳ |
| Consommation de la cellule (chaque minute, chaque coup), extinction à 0 % | le serveur (et le solo) | la charge est envoyée au joueur par pas de 1 %, et à 0 % (`syncItemModData`) ; le joueur éteint alors sa lame. Depuis la 0.2.5, un sabre allumé sans cellule (client modifié) est éteint par le serveur à la minute, et le joueur qui le tient en est prévenu (`syncItemActivated`) ⏳ |
| Insérer / retirer la cellule | action du Build 42 dont `complete()` tourne sur le serveur | le serveur crée ou retire les objets et prévient le joueur (`sendAddItemToContainer`, `sendRemoveItemFromContainer`, `syncItemModData`) ⏳ |
| Cellule fabriquée à 25 % | le serveur | `syncItemFields` ⏳ |
| Chargeur de batterie | le jeu (serveur) | rien de propre au mod ⏳ |
| Bourdonnement | le joueur qui tient le sabre (`client/`) | `emitter:playSound` est relayé aux voisins ; arrêt par identifiant, envoyé aux autres (`sendStopSound`) ⏳ |
| Volume du bourdonnement, touche | chaque joueur, pour lui | les autres entendent le bourdonnement au volume de base |
| Lumière de la lame | chaque joueur | lumière d'un objet tenu en main allumé, calculée par le jeu ⏳ |
| Lâcher ou poser le sabre allumé (0.2.1) | `start()` chez le joueur, `complete()` sur le serveur | la lame reste allumée des deux côtés ; le serveur note l'heure de pose dans le sabre, qui part au sol avec l'objet et arrive chez tous les joueurs, avec son modèle à lame. Depuis la 0.2.5, la copie du serveur prend aussi le modèle **sans** lame dès qu'un sabre éteint est lâché, posé ou rangé (`PSB_Drop.lua`), et chaque minute pour chaque sabre porté (sac, ceinture) : un sabre éteint puis posé ne montre plus sa lame au sol chez les autres ⏳ |
| Lueur d'un sabre posé allumé (0.2.1) | chaque joueur (`client/`), pour lui | chacun allume sa propre petite lumière, pour ses sabres et ceux des autres ; rien n'est envoyé ⏳ |
| Charge usée au sol (0.2.1) | estimée chez chaque joueur ; retirée par le serveur au ramassage | le serveur retire la charge à la minute qui suit le ramassage (ou au premier coup, ou en retirant la cellule) et l'envoie au joueur (`syncItemModData`) ⏳ |
| Modèle, texture et icône (0.2.1) | chaque joueur, depuis ses propres fichiers du mod | chacun voit la peinture de sa version du mod : tout le monde doit avoir la 0.2.1 pour voir la même chose. Rien ne passe par le réseau ⏳ |
| Butin | le serveur (`server/`, sous `if not isClient()`) | les meubles se remplissent sur le serveur |
| Conversion des anciennes cellules | là où le jeu décide (solo, serveur) | à l'insertion, au branchement sur le chargeur et au chargement de la case d'un chargeur ; à l'ouverture de la partie, en solo seulement (`OnGameStart` ne part pas sur un serveur) |

**Pour l'administrateur du serveur** :
- `Mods=PlasmaSaber` dans `Zomboid/Server/<nom du serveur>.ini` (et `WorkshopItems=` une fois le mod publié) ;
- les options de partie sont dans `Zomboid/Server/<nom du serveur>_SandboxVars.lua`, table `PlasmaSaber`
  (`OneHitKill = true`, `CellLifeMinutes = 240`, `HitCost = 0.5`, `DamageMultiplier = 1.0`,
  `LootMultiplier = 1.0`), ou dans les options de partie à la création du serveur ;
- anti-triche : rien à régler (le mod ne déplace pas les joueurs et ne change pas leur vitesse).

**Risques connus** (lus dans le code du mod et du jeu, ⏳ à vérifier à plusieurs) :
- un joueur qui contrôle le zombie retire lui aussi les dégâts de sa copie (sans la tuer). Si le serveur
  ignorait ce coup alors que ce joueur l'applique, sa copie resterait à 0 de santé, vivante, jusqu'à ce que le
  serveur la corrige ;
- sur le serveur, les dégâts de la lame allumée ne sont recalculés qu'à la minute de jeu suivante
  (`EveryOneMinute`) : juste après l'allumage, avec l'option « Un coup de lame allumée tue un zombie »
  désactivée, les premiers coups pourraient y compter comme lame éteinte. Avec l'option activée, le coup tue
  quand même (le mod regarde si la lame est allumée, pas ses dégâts) ;
- la conversion des anciennes cellules à l'ouverture de la partie ne se fait qu'en solo ;
- le volume du bourdonnement ne change que ce que tu entends ; l'arrêt du bourdonnement chez les autres
  joueurs n'est pas vérifié ;
- sabre posé allumé (0.2.1) : le jeu doit envoyer l'heure de pose (`modData`) avec l'objet posé, comme il
  envoie son état allumé. Si ce n'était pas le cas, les autres joueurs ne verraient pas la lueur : à vérifier à
  deux.

**Tester à plusieurs** :
1. Menu principal > **Héberger** (un vrai serveur, mais l'hôte est administrateur et l'anti-triche est coupé),
   avec le mod coché ; lancer le jeu en `-debug` pour avoir les lignes `[PlasmaSaber]`.
2. Un deuxième ordinateur rejoint la partie, avec le même mod copié dans son `Zomboid/mods/`.
3. À vérifier : l'autre joueur voit la lame **apparaître** à l'allumage et **disparaître** à l'extinction (0.2.5), et sa
   lumière ; il entend le bourdonnement puis son arrêt ; un joueur qui rejoint la partie pendant que le sabre est
   allumé le voit allumé ; l'autre s'éloigne loin (par exemple 200 cases), le sabre change d'état, il revient : il
   voit le bon modèle ; éteindre puis lâcher tout de suite : au sol, une poignée sans lame chez les deux ; un coup de
   lame allumée tue le zombie chez les deux, compté une seule fois ; éteint, le sabre reste faible ; la charge
   baisse chez celui qui frappe, la lame s'éteint à 0 % ; insérer et retirer la cellule ; le chargeur ; un sabre
   lâché allumé la nuit : l'autre joueur voit la lame et la lueur au sol ; le ramasser : la charge baisse du
   temps passé au sol.
4. Lire `~/Zomboid/console.txt` sur chaque ordinateur.

## Limites connues

| Problème | Ce qui se passe | Correction proposée |
|---|---|---|
| Ancienne cellule rangée ailleurs | une cellule d'avant la 0.1.6 qui n'est ni sur le personnage à l'ouverture de la partie ni sur un chargeur (meuble, sol, véhicule) s'affiche presque vide dans les menus du jeu jusqu'à ce qu'on l'insère dans le sabre ou la branche ; elle retrouve alors sa charge | — |
| Cellule neuve presque vide (très rare) | une cellule trouvée dont le jeu a tiré la charge au hasard entre 1 et 200 utilisations sur 10 millions (2 chances sur 100 000) est prise pour une ancienne et reçoit jusqu'à 100 % | — |
| L'armoire à fusils du prêteur sur gages | n'existe qu'à un endroit de la carte (Louisville) | à décider |
| Couleur de la lumière | blanc chaud, fixée par le jeu pour les lumières tenues en main ; la lueur au sol (0.2.1) est un blanc chaud choisi par le mod | — |
| Sabre posé vidé au sol (0.2.1) | la lueur s'éteint quand la charge estimée arrive à 0, mais le modèle garde sa lame jusqu'à ce qu'on le ramasse (la charge est alors mise à 0 et la lame s'éteint) | éteindre aussi le modèle au sol : demanderait au serveur de surveiller les sabres posés |
| Sabre allumé passé du sol à un meuble sans être pris en main (0.2.1) | le temps passé dans le meuble compte comme du temps au sol jusqu'à ce qu'un joueur le reprenne ; pas de lueur dans le meuble | — |
| Lueur au sol (0.2.1) | cherchée à 12 cases au plus autour du joueur, au même étage, 6 lumières au plus ; elle peut apparaître jusqu'à une seconde après la pose | — |

Pas encore testé en jeu : la nouvelle peinture de la 0.2.1 (en main, au sol, allumé et éteint, de jour et de nuit, icône), le coup qui tue un zombie (0.1.7), le curseur de volume, la touche du clavier, la cellule qui se vide jusqu'au bout,
le chargeur (corrigé en 0.1.6), les anciennes cellules, les recettes, la réparation, le butin (laboratoires
compris), le sabre posé au sol (allumé : lueur et charge, 0.2.1) ou à la ceinture (voir [CHANGELOG.md](CHANGELOG.md)), et le multijoueur (voir
[Multijoueur](#multijoueur)).

## Questions fréquentes

**Le sabre ne s'allume pas.** Il doit être **en main** : sinon l'option *Allumer* n'apparaît pas et la
touche ne fait rien. Il doit aussi contenir une cellule chargée : sinon un grésillement et le message « Pas de
cellule » ou « Cellule vide ».

**Je n'entends pas le bourdonnement.** Regarde le réglage *Volume du bourdonnement de la lame* dans
*OPTIONS > MODS > Sabre à rayons* (0 = coupé). En mode debug, la triche « Invisible » coupe tous les sons
du personnage ; depuis la 0.1.7, le bourdonnement s'entend quand même (joué par un point sonore qui suit le
personnage), mais pas les coups dans le vide.

**Ma cellule ne se recharge pas sur le chargeur.** Vérifie la version du mod : avant la 0.1.6, la cellule
ne se rechargeait pas tant que tu restais à côté. Ensuite, le chargeur doit être **allumé** et avoir du courant : un générateur à
portée, ou le secteur à l'intérieur d'une pièce. La charge monte d'environ 4 % par quart d'heure de jeu :
regarde-la dans *Chargeur de batterie* > *Retirer la batterie (x %)*.

**Le sabre est trop fort.** Désactive *Un coup de lame allumée tue un zombie* dans les options de la partie :
la lame allumée fait alors ses dégâts normaux (7 à 10).

**Le sabre se trouve où, le plus sûrement ?** Le fabriquer est plus sûr que le chercher : Électricité 5 et
un passage dans un magasin d'électronique (voir [Le fabriquer](#le-fabriquer)). Sinon, les meubles les plus
favorables sont l'armoire à fusils du prêteur sur gages de Louisville (≈ 1,2 %), les caisses militaires
rangées dans un bureau (≈ 0,7 %), puis le comptoir des magasins de BD (≈ 0,5 %), les laboratoires (≈ 0,4 %
par meuble, mais il y a beaucoup de meubles) et les entrepôts militaires.

## Signaler un bug

Préviens l'auteur (la personne qui t'a donné le mod) en donnant la version du mod (0.1.7), celle du jeu, et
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
| `.../media/lua/shared/PlasmaSaber/PSB_Core.lua` | état allumé/éteint, coup qui tue un zombie, charge, consommation, recette de la cellule, conversion des anciennes cellules ; sur le serveur, sabre allumé sans cellule éteint (0.2.5) |
| `.../media/lua/shared/TimedActions/PlasmaSaber/PSB_CellActions.lua` | actions insérer / retirer la cellule ; ancienne cellule branchée sur le chargeur |
| `.../media/lua/shared/TimedActions/PlasmaSaber/PSB_Drop.lua` | lâcher ou poser le sabre allumé : la lame reste allumée, l'heure de pose est notée (0.2.1) |
| `.../media/lua/client/PlasmaSaber/PSB_GroundGlow.lua` | lueur d'un sabre allumé posé au sol, chez chaque joueur (0.2.1) |
| `.../media/lua/client/PlasmaSaber/PSB_Client.lua` | menus, touche, bourdonnement, messages, options du joueur ; modèle du sabre tenu par les autres joueurs (0.2.5) |
| `.../media/lua/server/PlasmaSaber/PSB_Loot.lua` | butin |
| `make_model.py` | le constructeur du sabre : génère les modèles 3D (`Saber.x`, `SaberLit.x`), leur texture peinte et l'icône du sabre ; style A « acier, caoutchouc noir, lame blanc chaud » par défaut (`--style=B` ou `--style=C` pour les deux autres variantes montrées au joueur) |
| `texkit.py`, `icone.py`, `rendu3d.py` | utilisés par `make_model.py` : uv dépliées et peinture de la texture ; icône en pixel art ; petit moteur de rendu de l'icône |
| `make_assets.py` | génère l'icône et la texture de la cellule, `icon.png`, l'affiche, l'aperçu et les sons |
| `preview_model.py` | dessine un modèle `.x` en PNG, texture lissée comme en jeu, pour le vérifier sans Blender |
| `dev/test_saber.lua` | banc d'essai hors jeu (faux objets du jeu), qui vérifie aussi les noms affichés (Ray Saber / Sabre à rayons, plus de « plasma »), le vouvoiement des textes français et les identifiants gardés : doit finir par « ALL OK » ; Lua 5.3 ou plus récent (`string.pack`, pour la santé en float du jeu) |
| `dev/test_sol.lua` | banc d'essai hors jeu du sabre posé allumé (0.2.1) : lueur, charge usée au sol, ramassage, en solo, chez un joueur et sur un serveur, et le multijoueur de la 0.2.5 (sabre des autres joueurs, contrôles du serveur) ; `--mutations` casse exprès le code du mod de 37 façons, et chacune doit faire échouer le banc ; Lua 5.4 ou plus récent |
| `dev/disasm.py` | désassemble une méthode d'une classe Java du jeu (`projectzomboid.jar`) |
| `dev/hum_variants.py` | prototypes du bourdonnement et mesures (v0.1.3) |
| `docs/images/` | images de ce README |

Installation pour développer : lien symbolique de `~/Zomboid/Workshop/PlasmaSaber` vers le dossier `mod/`
de ce dépôt, puis activer le mod dans le jeu. Lancer le jeu avec `-debug` pour avoir les lignes de test
`[PlasmaSaber]` dans `~/Zomboid/console.txt`.

```sh
python3 -I -B make_model.py mod/Contents/mods/PlasmaSaber/42          # modèles 3D, texture, icône du sabre (style A)
python3 -I -B make_assets.py mod/Contents/mods/PlasmaSaber mod        # cellule, icon.png, affiche, sons
lua dev/test_saber.lua mod/Contents/mods/PlasmaSaber/42/media         # test hors jeu
lua dev/test_sol.lua                                                   # sabre posé allumé (doit finir par ALL OK)
lua dev/test_sol.lua --mutations                                       # 37 versions cassées : toutes attrapées
```

Options du constructeur `make_model.py` :
- `--style=A` (par défaut), `--style=B` (« laiton, cuir, lame vert pâle ») ou `--style=C` (« peinture noire,
  lame bleu pâle ») : les trois variantes montrées au joueur le 01/12/2026. Seule A est dans le mod.
- `--sortie=<dossier>` : écrit les deux modèles et la texture dans ce dossier, pour un essai, sans toucher au mod.
- `--sans-icones` : refait les modèles et la texture, pas l'icône.

Images de ce README (`docs/images/`), refaites en 0.2.1 :

```sh
M=mod/Contents/mods/PlasmaSaber/42; X=$M/media/models_X/PlasmaSaber; T=$M/media/textures
PNG=~/.claude/skills/pz-mod-docs/scripts/png_tools.py
cp $M/poster.png docs/images/affiche.png
python3 -I -B $PNG upscale $T/Item_PSB_PlasmaSaber.png docs/images/icone_sabre.png 4
python3 -I -B $PNG upscale $T/Item_PSB_SaberCell.png docs/images/icone_cellule_sabre.png 4
python3 -I -B preview_model.py $X/Saber.x $T/PlasmaSaber/Saber.png docs/images/rendu_sabre_eteint.png
python3 -I -B preview_model.py $X/SaberLit.x $T/PlasmaSaber/Saber.png docs/images/rendu_sabre_allume.png
```

Cartes de ce README (outils du skill `pz-mod-docs`, voir [Outils](#outils)) : `pz_map.py --overview --point
"x,y,étage,légende" … --out docs/images/ou_trouver.png` avec les 19 points de la légende de la carte, et
`pz_map.py --point … --out docs/images/carte_<ville>.png` avec les points de chaque plan. Les adresses
viennent de `pz_where.py --loot mod/.../PSB_Loot.lua --examples 20 --json` passé à `pz_map.py --from-where
… --markdown`, et les chances de `loot_chance.py --item <Module.Objet> --mod-loot mod/.../PSB_Loot.lua
--scripts mod/.../media/scripts`.

## Sources et outils

Tout ce sur quoi le mod s'appuie. Quand les sources se contredisent, c'est le code du jeu qui a raison.

### Ressources de tiers incluses

Aucune : tout ce que contient le mod a été fabriqué dans ce dépôt, donc aucun crédit à donner. Relancés dans
un dossier vide, `make_model.py` puis `make_assets.py` redonnent les 22 fichiers du mod (2 modèles, 7 images,
13 sons) à l'identique (vérifié le 2026-11-27, et de nouveau pour la 0.2.1 le 2026-12-01 ; pour la 0.2.4, le
2026-12-02, `make_assets.py` redonne ses fichiers à l'identique, la nouvelle cellule comprise). Ce que le mod prend au jeu est appelé par son nom, jamais
copié :

| Fichiers du mod | Fabriqués par | Ce qui vient du jeu |
|---|---|---|
| modèles `Saber.x`, `SaberLit.x`, leur texture et l'icône du sabre | `make_model.py` avec `texkit.py`, `icone.py`, `rendu3d.py` (formes calculées, texture peinte par le programme) | seulement le repère et les points d'attache du katana (`Katana.x`), en chiffres |
| texture de la cellule | `make_assets.py` (dessinée) | la disposition de la texture de la pile ; le maillage de la pile (`WorldItems/Battery`) est utilisé par son nom |
| icône de la cellule, `icon.png`, affiche | `make_assets.py`, affiche rendue avec `preview_model.py` | rien |
| 13 sons `PSB_*.wav` | `make_assets.py` (synthétisés) | rien ; sabre éteint : sons du tuyau en plomb du jeu, par leur nom |
| images du README | `preview_model.py`, `png_tools.py`, `pz_map.py` (carte dessinée d'après les fichiers de carte du jeu) | les données de carte (`worldmap.xml`, noms de rues), lues sans être copiées |

### Code du jeu (42.22.2)

| Comportement | Vérifié dans |
|---|---|
| Le chargeur accepte tout objet « drainable » ; vitesse 1/6 par heure, charge arrondie vers le bas en utilisations ; courant : générateur ou secteur dans une pièce ; heure de la dernière mise à jour sauvegardée | `IsoCarBatteryCharger.update`, `save`, `load` (`projectzomboid.jar`) |
| Charge d'un objet « drainable » : un nombre entier d'utilisations (au plus 1 / `UseDelta`, lu tel quel dans le script), sauvegardé tel quel | `DrainableComboItem.getMaxUses`, `getCurrentUsesFloat`, `setCurrentUsesFloat` ; `InventoryItem.save`, `load` ; `Item.DoParam` (`UseDelta`) |
| Brancher une batterie sur le chargeur (action enveloppée par le mod) | `media/lua/shared/TimedActions/ISConnectCarBatteryToChargerAction.lua` |
| `LoadGridsquare` : après que les objets de la case sont remis dans le monde, avant leur première mise à jour ; chargeur gardé dans les « objets spéciaux » de sa case | `IsoChunk.doLoadGridsquare` ; `IsoGridSquare.save`, `load`, `AddSpecialObject` |
| Ampoule de la recette (0.2.4) : `Base.LightBulb`, « Ampoule » en français ; une *Boîte d'ampoules* s'ouvre en 6 ampoules ; où le jeu les range (placards, garages, stations-service, toilettes, magasins d'électronique, Gigamart) | `media/scripts/generated/items/normal.txt` ; `media/lua/shared/Translate/FR/ItemName.json` ; `media/scripts/generated/recipes/recipes_packing.txt` (`UnpackBox6`) ; `media/lua/server/Items/ProceduralDistributions.lua` (`ClosetShelfGeneric`, `CrateMechanics`, `GasStorageMechanics`, `JanitorTools`, `ElectronicStoreLights`, `GigamartLightbulb`), lu avec `pz_where.py --item LightBulb LightBulbBox` |
| Son d'un coup porté au sol (`HitFloorSound`) | `CombatManager.attackCollisionCheck` |
| `OnWeaponHitCharacter` arrive avant les dégâts (`processHitDamage`, qui ne lit pas la santé, puis `hitConsequences`) | `IsoGameCharacter.Hit`, `IsoZombie.Hit`, `IsoGameCharacter.processHitDamage` |
| Santé d'un zombie : « Résistants » 3,5 à 3,8, « Normaux » 1,8 à 2,1, « Fragiles » 0,5 à 0,8, « Aléatoire » 0,5 à 3,8 | `IsoZombie.resetForReuse` |
| La santé se change depuis le Lua (`setHealth`, `getHealth`) ; mort à 0 ou moins ; dégâts retirés de la santé, ramenée à 0 dessous ; un zombie invulnérable ne perd rien | `IsoGameCharacter.setHealth`, `isDead`, `applyDamage` ; `CombatManager.applyDamage`, `applyGlobalDamageReductionMultipliers` ; Umbrella (`IsoGameCharacter.lua`) |
| Un coup mortel compte le zombie tué, puis le tue : `Kill` en solo, `die()` sur un serveur, rien chez un joueur en multijoueur | `IsoGameCharacter.hitConsequences` |
| En multijoueur, chez un joueur, les dégâts d'un zombie qu'il ne contrôle pas sont ignorés ; la mort envoyée par le serveur tue le zombie quelle que soit sa santé | `IsoZombie.hitConsequences`, `DeadCharacterPacket.processClient`, `IsoGameCharacter.dieNetwork` |
| Au chargement d'une sauvegarde, le jeu ne change que les options qu'elle contient : une option ajoutée depuis garde sa valeur par défaut (⏳ pas testé en jeu pour ce mod ; le mod prend aussi « activée » si la valeur manque) | `SandboxOptions.load` |
| Pièces de laboratoire : liste `TestingLab` ; `LaboratoryLockers` tirée par aucune pièce | `media/lua/server/Items/Distributions.lua` (`laboratory`) |
| Son menu propose les objets qui ont le tag `base:carbattery` et ne sont pas pleins, sous « Brancher une batterie de voiture » ; options et sous-menus du clic droit | `ISWorldObjectContextMenu.lua` (`handleCarBatteryCharger`, événement `OnFillWorldObjectContextMenu` après le menu du jeu), `ISContextMenu.lua` (`addGetUpOption`, `getOptionFromName`, `getSubMenu`, `insertOptionAfter`, `removeOptionByName`) |
| Le chargeur posé n'a pas d'image (sprite nil) ; le menu des entités lit l'image de chaque objet de la case | `IsoCarBatteryCharger.<init>(InventoryItem, IsoCell, IsoGridSquare)` (bytecode), `ISEntityUI.CanOpenWindowFor` (`ISEntityUI.lua:342`), `ISContextEntity.lua:18` |
| Menu *Allumer / Éteindre* d'un objet tenu en main | `ISInventoryPaneContextMenu.lua` (`onActivateItem`) |
| Lumière d'un objet allumé tenu en main, couleur fixée | `IsoGameCharacter$TorchInfo.set`, `LightingJNI.checkTorch` |
| Un objet n'éclaire que tenu en main ou accroché au personnage, jamais posé au sol | `IsoPlayer.getActiveLightItem`, `getTorchStrength` ; `IsoWorldInventoryObject.update`, `InventoryItem.shouldUpdateInWorld` |
| *Lâcher* et *Placer* un objet tenu passent par `ISUnequipAction` (`"drop"`, `"place"`), qui éteint tout objet allumé (`start`) et toute arme allumable (`complete`) ; *Lâcher* va au sol par une transaction, *Placer* par `ISDropWorldItemAction` | `ISInventoryPaneContextMenu.lua` (`dropItem`), `ISPlace3DItemCursor.lua`, `ISUnequipAction.lua`, `ISInventoryTransferAction.lua`, `ISDropWorldItemAction.lua` |
| Sur un serveur, une action du Lua n'est lancée que par `serverStart` et `complete` | `NetTimedAction.start`, `perform` |
| L'état allumé voyage et se sauvegarde avec l'objet ; le modèle posé d'une arme sans `WorldStaticModel` est son modèle d'arme | `InventoryItem.save`, `load`, `setActivated`, `isEmittingLight` ; `HandWeapon.getStaticModel` |
| Lumière ajoutée par le Lua, gardée seulement en mémoire | `IsoCell.addLamppost`, `removeLamppost` (`lamppostPositions`), `IsoLightSource` |
| Le son d'allumage d'un objet ne joue que s'il est chez un joueur de cet ordinateur | `InventoryItem.playActivateDeactivateSound`, `playSoundOnPlayer` |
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
| 0.2.5 — Allumer / éteindre en multijoueur : le serveur pose l'état reçu après le seul contrôle `canBeActivated`, puis le relaie aux joueurs proches ; chez eux, le jeu le pose sur l'objet tenu par ce joueur et joue le son, sans toucher au modèle ; sur le serveur, `syncItemActivated` envoie l'état au seul joueur qui tient l'objet | `SyncItemActivatedPacket.processServer`, `processClient`, `getItem`, `isConsistent` ; `LuaManager$GlobalObject.syncItemActivated` |
| 0.2.5 — Un joueur qui arrive, ou qui revient à portée, redemande les données de l'autre joueur ; le serveur renvoie les objets tenus en entier (sa copie, modèle compris) puis leur état allumé | `PlayerPacket.processClient` (`PlayerDataRequest`), `PlayerDataRequestPacket.processServer`, `GameServer.sendPlayerConnected`, `syncActivatedItems`, `EquipPacket.write`, `parse` ; `HandWeapon.save`, `load` (`weaponSprite`) |
| 0.2.5 — Chez un joueur, `getOnlinePlayers()` rend les joueurs connus de ce client ; `resetEquippedHandsModels` refait le modèle en main de tout personnage qui a un modèle | `LuaManager$GlobalObject.getOnlinePlayers`, `GameClient.getPlayers` ; `IsoGameCharacter.resetEquippedHandsModels` |
| Modèles de code suivis : actions B42, son suivi par identifiant, options du joueur | `ISConnectCarBatteryToChargerAction.lua`, `ISHandcraftAction.lua`, `PZAPI/ModOptions.lua` |
| Une phrase absente dans la langue du joueur reste en anglais ; `ES_MX` et `ES_CL` n'ont pas de langue de base (d'où la copie de `ES`) ; `Mod.json` traduit la description du `mod.info` dans la liste des mods ; un `language.json` dans un mod remplacerait la langue du jeu (le mod n'en a pas) | `Translator.forLanguageStack`, `Translator.tryFillMapFromFile`, `Translator.readModTranslation` (appelé par `ChooseGameInfo.readModInfoAux`), `LanguageFile` (clé `base`), `Languages.loadTranslateDirectory` ; `media/lua/shared/Translate/*/language.json` (aucun n'a de `base`) |
| Le jeu charge lui-même ses polices selon la langue ; la police chinoise (la même que pour le chinois traditionnel, « Noto Sans TC », 15 862 caractères) n'a pas une partie des caractères simplifiés, qui ne sont pas dessinés | `TextManager.Init`, `TextManager.getFontFilePath`, `AngelCodeFont.render` ; `media/fonts/CN/fonts.txt`, `media/fonts/CN/1x/zomboidSmallChinese.fnt`, `media/fonts/RU/fonts.txt` |
| Noms du jeu repris dans les traductions (objets, compétences, artisanat, options, « option de partie ») et registre de chaque langue (tutoiement, guillemets, point décimal) | `media/lua/shared/Translate/ES/`, `PTBR/`, `RU/`, `CN/` (`ItemName.json`, `IG_UI.json`, `Sandbox.json`, `UI.json`, `ContextMenu.json`) |

### Documentation et outils de la communauté

| Source | Rôle pour ce mod |
|---|---|
| [Umbrella](https://github.com/PZ-Umbrella/Umbrella) (42.22.2) | API Lua du jeu pour l'éditeur (extension EmmyLua de VS Code, via `.emmyrc.json`, non versionné). Les méthodes, fonctions et événements appelés par le mod y existent tous (vérifié par leur nom, v0.1.6 : `getCurrentUses`, `setHitFloorSound`, `getBattery`, `OnGameStart` compris ; v0.2.5 : `getOnlinePlayers`, `IsoPlayer:isLocalPlayer`, `IsoGameCharacter:resetEquippedHandsModels`, `HandWeapon:setWeaponSprite`). |
| [PZ-API-Docs](https://pz-wiki-modding.github.io/PZ-API-Docs/) et [pz-scripts-data](https://github.com/PZ-Wiki-Modding/pz-scripts-data) | clés des scripts : toutes celles du mod existent ; `KnockdownMod` (copié du katana), obsolète et sans effet, est retiré depuis la 0.1.6 (données 42.21.0 ; le site affiche la 42.22.2) |
| [ZomboidDecompiler](https://github.com/demiurgeQuantified/ZomboidDecompiler) | téléchargé, pas utilisé (dépôt archivé) : le code Java est lu avec de petits désassembleurs (`dev/disasm.py`) |

Umbrella, PZ-API-Docs et ZomboidDecompiler sont téléchargés sur la machine de l'auteur, dans un dossier
`tools/` non versionné (à re-télécharger depuis les liens ci-dessus). PZwiki bloque la lecture automatique :
il n'a pas servi de source.

### Mods d'autres auteurs étudiés

Aucun.

### Outils

| Outil | Rôle |
|---|---|
| `make_model.py`, `make_assets.py`, `preview_model.py` | modèles, textures, icônes, affiche, sons ; rendu d'un modèle `.x` (texture lissée) |
| `texkit.py`, `icone.py`, `rendu3d.py` | constructeur de la 0.2.1 : uv vraiment dépliées et texture peinte texel par texel (matière, usure, crasse par occlusion ambiante, grain) ; icône en pixel art tirée du modèle (même méthode que l'icône de la Lame du Visiteur de Knox Visitor) ; petit moteur de rendu |
| `pz_style.py` (et son guide `references/style-pz.md`) | mesure l'esprit graphique du jeu (couleurs sourdes, pas de fluo ni de blanc pur, grain, usure) en comparant une texture, une icône ou un rendu aux fichiers du jeu 42.22.2 ; a servi à la peinture de la 0.2.1 |
| `dev/test_saber.lua`, `dev/test_sol.lua`, `dev/disasm.py`, `dev/hum_variants.py` | bancs d'essai hors jeu (le second avec ses 37 mutations), lecture du code Java du jeu, mesures des sons |
| `pz_where.py` | « Où le trouver » : listes de butin → pièces → villes, rues, coordonnées |
| `loot_chance.py` | chance exacte par meuble (choix de la liste, catégorie de l'objet, préréglage *Apocalypse*) |
| `pz_map.py` | cartes de ce README, dessinées d'après les fichiers de carte du jeu |
| `png_tools.py` | icônes agrandies sans flou |
| `check_readme.py` | contrôle de ce README (sections, images, objets cités, butin) |
| `check_translations.py` (skill `pz-mod-docs`) | contrôle des traductions : dans chaque langue, mêmes clés, paramètres (`%1`, `%%`) et balises que EN, JSON valide sans clé en double, textes restés en anglais, caractères absents des polices du jeu (`--game`) |

Les six derniers sont les outils de documentation de l'auteur (skill Claude Code `pz-mod-docs`, rangé hors
de ce dépôt dans `~/.claude/skills/pz-mod-docs/scripts/`). Le README a été relu par un agent indépendant,
puis contrôlé par `check_readme.py`.

### Recherches

- **Histoire de la série** (01/12/2026) : la bible de l'histoire de la série Knox Visitor et sa relecture, faites
  par des agents et validées par le joueur (hors dépôt). Elles fixent la règle des textes : une seule promesse des
  années 50 et deux constructeurs (les bricoleurs et les visiteurs), rien de repris d'un film, d'une série, d'un
  livre ou d'un jeu. Les textes de la 0.2.3 en viennent.

### Tests en jeu

- Journal du jeu (`~/Zomboid/console.txt` et `~/Zomboid/Logs/`) : parties lancées avec `-debug`, où le mod
  écrit des lignes `[PlasmaSaber]` ; réglages de triche du mode debug (`~/Zomboid/Lua/CheatPanel.ini`).
- Vidéos et retours du joueur (sons, lumière).
- Résultats de chaque version : [CHANGELOG.md](CHANGELOG.md).
