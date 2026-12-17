# Règles du dépôt

Guide pratique de négociation et de leadership, en site web interactif.
Il s'appuie à la fois sur les ouvrages de praticiens et sur la recherche scientifique,
avec la dimension interculturelle, pour rester utilisable partout.

Public : toute personne qui négocie ou dirige au quotidien.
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

## Sources et droits

- Toute affirmation sur la page renvoie à une source de `src/content/sources.ts`, avec DOI quand il existe.
- Section bibliographie complète.
- Les idées des méthodes de praticiens se citent avec leurs auteurs.
  Leurs noms déposés (PACIFICAT, HERMIONE), leurs textes, schémas et grilles ne sont jamais repris.
- Schémas, exemples, cas et exercices sont originaux. Les cas sont fictifs.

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

## Design

- Vrai responsive : toutes les largeurs et hauteurs de 320 px à la 4K, pas seulement les extrêmes.
  Contrôle : `balayage.py` puis `tailles.py --tailles toutes` du skill `conception-site-web`.
- Thèmes clair et sombre soignés, toute couleur passe par un jeton.
- Pictogrammes et personnages au feutre noir avec aplat pastel décalé.
