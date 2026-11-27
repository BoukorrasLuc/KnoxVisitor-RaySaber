# Journal des versions

Légende des tests en jeu : ✅ vérifié · ❌ problème · ⏳ pas encore testé

## 0.1.5 — 2026-11-27

Suite à l'écoute de la démo de la 0.1.4 : « beaucoup trop fort encore ».

- Bourdonnement de la lame allumée : volume de base 0,2 → 0,06, encore environ trois fois moins fort
  (−10,5 dB ; −20 dB par rapport à la 0.1.3).
- Nouvelle option du joueur dans *Options > Mods > Sabre à plasma* : « Volume du bourdonnement de la
  lame », de 0 (coupé) à 300, 100 = volume de base. Le réglage s'applique tout de suite, même lame
  allumée, et ne change que ce que le joueur entend (en multijoueur, les autres entendent le volume
  de base).
- Journal : « hum start #1, volume 100% » et « hum volume 40% » quand le réglage change.
- Fichier d'écoute (hors du mod) : essais_sons/6_demo_bourdonnement_tres_discret.wav (bourdonnement
  10 dB plus bas que dans la démo n° 5).

Tests :
- ✅ simulation Lua hors jeu : volume appliqué au démarrage, suivi du réglage (40 %, 250 %), arrêt à 0
  sans relance, reprise quand on remonte le réglage
- ⏳ écoute de la démo n° 6 et test en jeu (le réglage apparaît dans Options > Mods)

## 0.1.4 — 2026-11-27

Suite au test en jeu de la 0.1.3 : « c'est mieux pour les bruits, mais le bruit de fond du sabre allumé
devrait être beaucoup moins fort ».

- Bourdonnement de la lame allumée : volume 0,6 → 0,2, soit trois fois moins fort (environ −9,5 dB).
  Allumage, extinction, mouvements et coups ne changent pas.
- Fichier d'écoute (hors du mod, dossier essais_sons/) : 5_demo_bourdonnement_plus_discret.wav.

Tests :
- ❌ démo n° 5 écoutée par le joueur : bourdonnement « beaucoup trop fort encore » (corrigé en 0.1.5)

## 0.1.3 — 2026-11-27

Suite au 3ᵉ test de la 0.1.2 : « le bruit du sabre allumé est très bizarre ».

Cause trouvée en mesurant l'ancien bourdonnement : il mélangeait deux notes très proches (90 et 91 Hz),
qui font varier le volume de 4,4 dB deux fois par seconde (un « wa-wa » continu), plus une onde carrée
qui grésillait.

- Nouveau timbre de la lame : une seule note (90 Hz) et ses harmoniques, l'essentiel entre 150 et 600 Hz
  pour rester audible sur un ordinateur portable, un léger grésillement électrique vers 1800 Hz, une
  respiration à peine perceptible (moins de 1 dB au lieu de 4,4 dB). Même volume moyen qu'avant.
- Le même timbre sert à l'allumage, à l'extinction et aux mouvements de lame, qui perdent aussi le « wa-wa ».
- Fichiers d'écoute (hors du mod, dossier essais_sons/, non publié) : l'ancien bourdonnement, une démo du
  nouveau sabre (allumage, bourdonnement, coups, extinction) et deux autres timbres possibles
  (B grave et doux, C plus électrique) si le A ne plaît pas.

Tests :
- ✅ mesures hors jeu du nouveau bourdonnement : variation de volume 0,7 dB, raccord de boucle propre,
  74 % de l'énergie entre 150 et 600 Hz (comme avant), même volume moyen (−12,9 dBFS)
- ✅ écoute par le joueur hors du jeu : il aime la démo du nouveau sabre (allumage, bourdonnement A, coups,
  extinction), c'est-à-dire exactement les sons du mod : timbre A gardé
- ✅ lumière de la lame allumée (inchangée depuis la 0.1.0) : vérifiée par le joueur dans une chambre,
  lors d'une partie précédente
- ⏳ test en jeu du nouveau son ; extinction quand la cellule est vide, chargeur de batterie, recettes,
  sabre posé au sol, ceinture, multijoueur

Test en jeu du 2026-11-27 (42.22.2, solo, -debug, Invisible décoché), d'après console.txt et le joueur :
- ✅ aucune erreur Lua ; « hum start #1 » une seule fois ; coups à 0,5 % chacun
- ✅ le joueur trouve les sons mieux qu'avant
- ❌ bourdonnement de la lame allumée beaucoup trop fort (corrigé en 0.1.4)

## 0.1.2 — 2026-11-27

Suite au test de la 0.1.1 : le bourdonnement était relancé environ 6 fois par seconde (1147 fois
pendant que la lame était allumée). Le mod n'était pas en cause : la triche « Invisible » du mode debug était cochée, et le jeu
coupe alors tous les sons du personnage (vérifié dans le code du jeu :
CharacterSoundEmitter.playSound renvoie 0 pour un personnage invisible). Cela explique aussi les sons
absents de la vidéo de la 0.1.0 (allumage, extinction, grésillement et cellule passent par la même
fonction). Le fichier son boucle bien tout seul (loop = true est appliqué aux fichiers .wav,
vérifié dans le code du jeu).

- Personnage invisible : le bourdonnement n'est plus relancé dans le vide ; une seule ligne de
  journal (« hum skipped: player invisible ») et une note à l'allumage.
- Si le jeu refuse le son pour une autre raison : un seul essai par allumage
  (« hum start #1 FAILED (sound id 0) ») au lieu de 6 par seconde.
- Journal : baisse de charge lame allumée affichée au dixième (« 99.6% » au lieu de « 100% »).

Tests :
- ✅ simulation Lua hors jeu (personnage invisible, redevenu visible, son refusé)

Test en jeu du 2026-11-27 (42.22.2, solo, -debug, triche Invisible toujours cochée, God Mode décoché),
d'après console.txt :
- ✅ aucune erreur Lua dans tout le journal (ni du sabre, ni du Retro Ray Gun 0.2.3)
- ✅ cellule insérée (100 %), retirée (rendue à 100 %), puis remise (100 %) : la charge est conservée
- ✅ sabre allumé par le menu ; personnage invisible : une seule note et une seule ligne
  « hum skipped », plus aucun bourdonnement relancé dans le vide (0 au lieu de 1147)
- ✅ baisse de charge affichée au dixième (99.6 %, 94.8 %)
- ✅ chaque coup retire 0,5 % (97,9 → 97,4, 97,0 → 96,5, 95,7 → 95,2 %)
- ✅ sabre éteint tout seul en quittant les mains (« left hands », à 94 %)
- ⏳ sons et bourdonnement : toujours muets, la triche Invisible était encore cochée
- ⏳ lumière la nuit, extinction quand la cellule est vide, chargeur de batterie, recettes, sabre posé
  au sol, ceinture, multijoueur

2ᵉ test en jeu du 2026-11-27 (42.22.2, solo, -debug, God Mode coché, Invisible décoché en cours de partie),
d'après console.txt :
- ✅ aucune erreur Lua dans tout le journal
- ✅ sabre allumé encore invisible (note + « hum skipped »), puis dès la case Invisible décochée :
  « hum start #1 » une seule fois, sans aucune relance jusqu'à la sortie (plus de 4000 images, soit au
  moins 35 secondes à 120 images/s pour un fichier de 2 secondes) : le bourdonnement boucle tout seul
- ✅ 8 coups, 0,5 % chacun (98,3 → 91,8 %)
- ⏳ ce que le joueur a entendu (bourdonnement, mouvements, coups) : le journal ne le dit pas
- ⏳ lumière la nuit, extinction quand la cellule est vide, chargeur de batterie, recettes, sabre posé
  au sol, ceinture, multijoueur

3ᵉ test en jeu du 2026-11-27 (42.22.2, solo, -debug, God Mode coché, Invisible décoché), d'après
console.txt et le joueur :
- ✅ aucune erreur Lua dans tout le journal
- ✅ partie quittée sabre allumé puis rechargée : le sabre revient allumé (91 %) et le bourdonnement
  repart tout de suite
- ✅ extinction en quittant les mains (87 %) : « hum stop », le bourdonnement s'arrête
- ✅ rallumé à 87 % : « hum start #1 » une seule fois ; coups à 0,5 % chacun
- ❌ le joueur trouve le bruit du sabre allumé « très bizarre » (corrigé en 0.1.3)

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

Test en jeu du 2026-11-27 (42.22.2, solo, -debug, triches Invisible et God Mode cochées), d'après
console.txt :
- ✅ aucune erreur Lua du mod
- ✅ cellule insérée (100 %), sabre allumé par le menu
- ✅ baisse de charge lame allumée, par paliers réguliers (100 → 95 → 90 → 88 %)
- ✅ chaque coup retire 0,5 % (93,8 → 93,3 → 92,8 %)
- ✅ sabre éteint tout seul en quittant les mains (« left hands », à 88 %), puis Retro Ray Gun utilisé
  sans souci
- ❌ bourdonnement relancé à chaque contrôle (1147 fois) : le jeu ne le jouait pas, le personnage étant
  invisible (voir 0.1.2)
- ⏳ sons (muets à cause de la triche Invisible), lumière la nuit, extinction quand la cellule est vide,
  retrait de la cellule, chargeur de batterie, recettes, sabre posé au sol, ceinture, multijoueur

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
