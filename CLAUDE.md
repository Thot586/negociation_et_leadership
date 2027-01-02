# Règles du dépôt

Guide pratique de négociation et de leadership, en site web interactif.
Il s'appuie à la fois sur les ouvrages de praticiens et sur la recherche scientifique,
avec la dimension interculturelle, pour rester utilisable partout.

Public : toute personne qui négocie ou dirige au quotidien. Public neutre : l'auteur n'est pas la cible.
Aucun pays mis en avant, aucun lieu réel ni détail tiré de sa vie (ville, hôpital, pays d'origine) dans les cas et les encadrés.
Contextes visés : une équipe soignante, une jeune entreprise, la famille,
les patients, les collaborations de recherche.

React + TypeScript + Vite, avec les outils nécessaires selon les besoins.

Méthode générale : skills `conception-site-web`, `ecriture-sans-formules`, `falc`,
`illustrations-autonomes`, `videos-pas-a-pas`. Ce fichier ne garde que ce qui est propre à ce guide.

## Démarche

1. Recherche large d'abord : ouvrages de praticiens, méta-analyses, études, travaux interculturels.
   Chaque source est classée par niveau de preuve.
2. Rédaction ensuite, élaguée au maximum : seul ce qui change la pratique reste sur la page.
   Le reste va dans la bibliographie.
3. Chaque conseil affiche son niveau de preuve : méta-analyses, étude isolée, avis de praticiens.

## Structure

Deux grandes parties, négociation et leadership.
Au centre, communes aux deux : le stress, l'écoute, la maîtrise des émotions.

Cycle de négociation, avec nos propres mots et sans acronyme :

- Avant : mon état ; ce que je veux vraiment ; si on ne s'entend pas ;
  l'autre et ceux qui comptent ; ce qu'on peut échanger ; le terrain commun.
- Pendant : écouter et vérifier ; agrandir avant de partager ; tenir sous pression.
- Conclure : un engagement clair, point par point.
- Après : débriefer, réparer si besoin.
- À chaque étape : un filtre éthique, aucune manipulation.

Deux vitesses : une version courte pour le quotidien, une version complète pour les accords importants.
Un interrupteur « Court / Complet », un champ `vitesse` par geste : rien n'est écrit deux fois.

### Plan validé : 24 fiches

- Socle : 1 Posture de départ ; 2 Le stress : repérer son état, redescendre ou se relancer ;
  3 Écouter et vérifier ; 4 Les émotions ; 5 Empathie et affirmation de soi.
- Négocier, avant : 6 Mon état et ce que je veux vraiment ; 7 Si on ne s'entend pas, et le pouvoir ;
  8 L'autre et ceux qui comptent ; 9 Ce qu'on peut échanger et le terrain commun.
- Pendant : 10 Agrandir avant de partager, et la première offre ; 11 Tenir sous pression ;
  12 Honnêteté, confiance et filtre éthique.
- Conclure et après : 13 Un engagement clair ; 14 Débriefer et réparer.
- Diriger : 15 Autorité, influence et sécurité psychologique ; 16 Donner et recevoir un retour ;
  17 Décider et déléguer ; 18 Équipe de soins : briefings, alerte, crise.
- Contextes : 19 Patients ; 20 Famille ; 21 Jeune entreprise ; 22 Entre cultures, sans pays mis en avant.
- Cas d'école : 23 Munich et Cuba côte à côte.
- Progresser : 24 S'entraîner, carte de cinq lignes, « Mon profil ».

Règles du plan :
- Au plus 3 exemples repliés par fiche. Une fiche de contexte renvoie aux gestes du cycle, sans les réexpliquer.
- Munich et Cuba : frise de Munich en ouverture (un écran), un encadré de deux lignes par étape du cycle,
  la comparaison complète en fiche 23. Un cas historique illustre, il ne prouve pas : c'est écrit. Ton sobre.
- Un vrai ou faux en fin de chaque partie : questions d'abord, réponses ensuite.
- Présentation en modules (un par partie), écran de composition pour cocher les fiches d'une séance,
  plan général rappelé entre deux fiches, aucune durée affichée.
- « Mon profil » : une dizaine de questions sur stress, écoute, émotions ; pas de score ; 2 ou 3 fiches conseillées. Construit en dernier.
- Ordre de production : planche de référence des illustrations validée par l'auteur, puis fiche pilote 3
  « Écouter et vérifier » complète dans les deux modes, puis le reste par lots.

Recherche : `recherche/01` à `08` (sources), `recherche/09-synthese.md` (tri, bibliographie commune, points à vérifier).

## Sources et droits

- Toute affirmation sur la page renvoie à une source de `src/content/sources.ts`, avec DOI quand il existe.
- Une vue pour les sources, par niveau de preuve, séparée du glossaire. Chaque renvoi du texte ouvre sa référence (`#s-<id>`).
- Les idées des méthodes de praticiens se citent avec leurs auteurs.
  Leurs noms déposés (PACIFICAT, HERMIONE), leurs textes, schémas et grilles ne sont jamais repris.
- Schémas, exemples, cas et exercices sont originaux. Les cas sont fictifs.

## Factuel, sans pseudo-science

- Rien qui ne tienne pas devant la recherche : ni synergologie, ni « décodage » du langage corporel,
  ni mouvements des yeux de la PNL, ni micro-expressions pour repérer un mensonge, ni ligne de base corporelle.
  Lire le mensonge dans le corps donne à peine mieux que le hasard (54 %). Ces idées se citent seulement pour dire qu'elles sont contredites, sources à l'appui.
- Un geste n'a pas de sens fixe : jamais « bras croisés = fermeture » ni « regard à gauche = mensonge ».
  Dans les dessins, une posture montre l'état que le cas fictif décrit ; elle ne sert pas à deviner ce que pense quelqu'un.
- Ce qui vient des praticiens sans données reste noté « avis de praticiens », jamais présenté comme prouvé.

## Contenu de chaque fiche

- L'essentiel visible en haut : une idée, quelques gestes.
- Beaucoup d'exemples par contexte, repliés d'avance.
- Une version maladroite et une version réussie, puis un débriefing.
- Un tableau de ce qu'il faut faire et éviter, en cartes sur téléphone.
- Une vidéo pas à pas quand la pratique s'y prête.

## Confidentialité

- Le module « Mon profil » et le carnet de débriefing restent sur l'appareil du lecteur.
  Aucun envoi vers un serveur, aucun nom, export possible.
- Aucune donnée personnelle, de patient ou de proche dans ce dépôt.

## Écriture

- Jamais de tiret cadratin, nulle part : textes, code, commentaires.
- Textes du site en FALC, mots difficiles reliés au glossaire.
- Aucune formulation robotique ou forcée, aucun mode d'emploi de la page dans le texte.

## Navigation et accueil

- Un seul nom par partie, partout : Socle, Négocier, Diriger, En pratique. La couleur désigne la partie.
- Une seule barre, fine et opaque : elle reste en haut quand le lecteur descend (règle du propriétaire, 27 décembre 2026).
  Elle vient du socle (`vendor/socle/barre.css`), jamais modifié ici.
  À gauche, la maison puis le retour, à toutes les tailles (même règle) ; le retour manque seulement sur l'accueil.
  Au centre, où l'on est (partie, étape du cycle, fiche, rang), qui ouvre le plan complet.
  Sous 560 px, le thème est au bas du plan.
- Une fenêtre (`src/components/Fenetre.tsx`) a une tête qui reste : titre, « i » (1 ou 2 phrases), « Fermer ».
- Accueil : quatre entrées par besoin, les situations précises, la carte du cycle Avant, Pendant, Conclure, Après,
  puis toutes les fiches en colonnes, sans cartes.
- Une fiche, toujours dans le même ordre : l'idée, les gestes numérotés, la vidéo juste après,
  « À essayer » (un moment du quotidien, deux ou trois étapes tirées des gestes, une question de bilan reliée au carnet ;
  ni en fiche 23, cas historique, ni en fiche 24, l'entraînement lui-même), puis « Pour aller plus loin » replié (outils, exemples, à faire et à éviter, comparaisons, détail).
- Le niveau de preuve est une jauge neutre, de 1 à 4 points, à côté de chaque geste.

## Deux modes, un seul contenu

- Lecture : texte complet en FALC, défilement écran par écran au clavier.
- Présentation : style télégraphique à l'écran, phrases complètes dans les notes de l'orateur.
  Mise en page qui s'adapte à chaque taille et format d'écran (unités de conteneur), jamais une diapositive fixe mise à l'échelle.
  Touches de télécommande, écran noir, plein écran, vue d'ensemble, vue orateur synchronisée : voir `recherche/08-technique-presentation.md`.
- Toujours savoir où l'on en est, dans les deux modes : partie, fiche, progression, plan général rappelé entre les chapitres.
  Reprendre là où l'on s'était arrêté lors d'une visite précédente (position gardée sur l'appareil, sans donnée personnelle).

## Design

- Vrai responsive : toutes les largeurs et hauteurs de 320 px à la 4K, pas seulement les extrêmes.
  Contrôle : `balayage.py` puis `tailles.py --tailles toutes` du skill `conception-site-web`.
- Illustrations travaillées avec minutie, de niveau professionnel : jamais de traits grossiers ni de dessin simpliste.
- Une illustration SVG ou interactive plutôt qu'un long texte, chaque fois que c'est possible.
  Graphiques compris : chiffres de la recherche, comparaisons, effets mesurés.
- Tableaux (à faire et à éviter, comparaisons) et vidéos pas à pas pour chaque partie pratique.
- Thèmes clair et sombre soignés, toute couleur passe par un jeton.
- Personnes dans une image fixe : à la gouache, sans contour noir, d'après un corps posé en 3D. Une image peinte ne porte
  aucun texte : le titre et les répliques sont dans la page (champ `echange` d'une illustration). Quand 2 façons se
  comparent, l'image montre celle qui aide, l'autre reste en texte (champ `autre`). Voir `docs/illustrations/personnages.md`.
- Schémas et pictogrammes sans personne : au feutre noir, avec un aplat pastel décalé.
- Un tableau ou une liste s'écrit en vrai texte, jamais en dessin.
- Personnes dans une vidéo : à la gouache aussi, les mêmes têtes et les mêmes habits que dans les images fixes. Chaque geste est
  une image peinte d'après la 3D (`tools/art/videos/lutins/`), fabriquée dans le dépôt `fenohasina-village` par
  `illustrations/gouache/scenes/table_commun.py` ; la mine change sans repeindre le corps.
- Personnes en corps entiers, avec leurs mains et leurs pieds : assises à une vraie table ou sur une chaise, debout, en marche.
  Outils communs des vidéos : `tools/art/videos/gouache.py` (personnes, décor, montage) et `outils.py` (textes, cartons, horloge).
- Rythme d'une vidéo : chaque passage reste 1 seconde, plus le temps de lire ses mots nouveaux à 130 mots par minute
  (`tools/art/videos/rythme.py`). Les gestes et le souffle gardent leur vitesse, le temps ajouté est une pause. Règle du
  propriétaire, 2 janvier 2027 : il trouvait les vidéos trop rapides à suivre. Après un changement de texte ou de durée : refaire
  le film, reporter les repères dans la fiche, puis `python3 tools/art/videos/rythme.py --verifie`.
