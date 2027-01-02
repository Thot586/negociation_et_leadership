# Personnages et teintes du guide

## Les personnes peintes, dans les images fixes

Depuis le 27 décembre 2026, une personne se peint à la gouache, sans contour noir. Le kit, les mains et la marche à suivre
sont dans le dépôt privé `fenohasina-village`, dossier `illustrations/`. Une même personne garde sa tête et son habit
d'une image à l'autre. Tous les cas sont fictifs.

| Image | Qui | Signes qui restent |
| --- | --- | --- |
| `redire.webp` | Camille, encadre l'équipe, 48 ans | cheveux crépus courts, pull vert forêt |
| | Sacha, en soins, 28 ans | cheveux châtain clair attachés bas, pull prune |
| `soir.webp` | Jo, 38 ans | cheveux noirs courts, barbe courte, pull rouille |
| | Alix, 36 ans | cheveux auburn courts et ondulés, pull bleu canard |
| `dossiers.webp` | La cheffe, 50 ans | chignon haut gris et noir, haut bleu pétrole |
| | Rose, interne, 26 ans | queue haute blond foncé, tenue framboise, stéthoscope |
| `visite.webp` | Le médecin, 55 ans | cheveux blancs courts, lunettes, blouse blanche, chemise bleue |
| | Inès, infirmière, 40 ans | chignon bas noir, tunique vert profond |
| `refus.webp` | Le patient, 35 ans | cheveux châtains, barbe courte, chemise bleu jean |
| | La psychiatre, 45 ans | carré noir lisse, pull bordeaux |

## Les personnes des vidéos

Depuis le 2 janvier 2027, les vidéos montrent les mêmes personnes, peintes de la même façon. Une personne garde sa tête
et son habit d'une vidéo à l'autre. Les personnes du tableau ci-dessus jouent aussi dans les vidéos, sans blouse ni
stéthoscope, avec le même haut.

| Qui | Dans | Haut |
| --- | --- | --- |
| Camille | `respirer`, `ecouter_verifier`, `emotions_accueil` | vert forêt |
| Sacha | `ecouter_verifier` | prune |
| Noa | `ecouter_verifier`, `emotions_accueil` | bleu |
| Le visiteur | `emotions_accueil` | terre cuite |
| Alix et Mia | `matin_tendu` | bleu canard, jaune |
| Sam | `associe_hesite`, `client_presse`, `refus_public`, `retard_cache`, `seul_investisseur`, `trois_offres` | bleu roi |
| Alex | `associe_hesite` | cuivre |
| L'associée | `client_presse` | violet |
| Le directeur, 2 membres de l'équipe | `refus_public` | brun, violet clair, vert d'eau |
| La responsable | `retard_cache` | violet |
| La personne du fonds | `seul_investisseur` | vert sapin |
| Le client | `trois_offres` | terre cuite |
| Malo | `appel_saed`, `dose_inquiete`, `engagement_clair`, `jeu_de_role`, `sortie_samedi` | vert sauge |
| Rose | `appel_saed`, `retour_travail`, `sortie_samedi` | framboise |
| Inès | `dose_inquiete`, `engagement_clair`, `jeu_de_role`, `sortie_samedi` | vert profond |
| Le médecin | `dose_inquiete`, `sortie_samedi` | bleu clair |
| La cadre | `engagement_clair`, `retour_reunion` | ocre |
| 2 infirmières | `retour_reunion` | bleu, vert d'eau |
| La cheffe | `retour_travail` | bleu pétrole |
| Le patient | `refus_traitement`, `jeu_de_role`, `sortie_samedi` | bleu jean |
| La psychiatre | `refus_traitement` | bordeaux |
| Le psychiatre de liaison | `lit_medecine` | indigo |
| La cadre de médecine | `lit_medecine` | brun doré |
| Kim, le partenaire | `budget_refuse` | bleu canard, brique |
| Ana, la personne de la plateforme | `devis_plateforme` | bleu, vert |
| Yaël, la fondatrice, le collègue | `salaire_yael` | bleu, terre cuite, vert tendre |
| Hugo, Paul, Nour | `trois_tiers` | bleu, moutarde, vert |

Refaire une personne : `illustrations/gouache/scenes/table_commun.py lutin <qui> <geste> <dossier>` dans `fenohasina-village`,
puis `mines` pour ses mines. Le dossier à remplir ici est `tools/art/videos/lutins/`. Refaire une vidéo :
`python tools/art/videos/<nom>.py` ; `--images 3,12` rend seulement des images fixes.

## Les bonhommes au feutre, avant 2027

Plus aucune image du guide ne les montre. La suite est gardée pour les teintes des schémas et pour l'histoire.

Style : trait de feutre presque noir, épaisseur variable, un aplat pastel décalé, personnages ronds et neutres,
sans cheveux, sans vêtements, sans couleur de peau. Code : `tools/art/personnage.py`.

## Les teintes et leur rôle

Fixées pour tout le guide. Les mêmes jetons servent en clair et en sombre.
Les personnes ne portent jamais une teinte proche de la peau (pêche, sable) :
un lecteur neuf lisait le personnage pêche comme « nu ».

| Teinte | Clair | Sombre | Rôle |
| --- | --- | --- | --- |
| ciel | `#B6D3F0` | `#2f4d72` | moi, le lecteur |
| lavande | `#D9D2EE` | `#463d68` | l'autre partie |
| sauge | `#C1DECB` | `#2e5442` | une collègue, l'équipe ; l'accord dans un schéma |
| jaune | `#F8E38A` | `#6a5a12` | un enfant, les proches |
| pêche | `#F6D2C2` | `#6b3d2c` | tension, alerte (schémas seulement) |
| sable | `#EFE3C4` | `#5a4d2c` | objets, décor |
| gris | `#D5D8DC` | `#3b4046` | neutre, étapes d'une méthode, point de départ d'un graphique |

Menthe est écartée : un lecteur neuf la confondait avec sauge.

## Les personnages qui reviennent

| Qui | Teinte | Carrure | Taille | Remarque |
| --- | --- | --- | --- | --- |
| Moi | ciel | 1 | 1 | regard vers l'autre, souvent à gauche de l'image |
| L'autre partie | lavande | 1,15 | 1,07 | un peu plus grand, épaules plus larges |
| Une collègue | sauge | 0,92 | 0,95 | un peu plus petite, ventre arrondi |
| Un enfant | jaune | 0,86 | tête de 0,82 R, corps court | de face, chaussures vues de face |

Les expressions et les postures se montrent sur « Moi » (ciel), sauf quand la scène dit qui les porte :
la teinte suit la personne, jamais l'émotion.

## Construction

- Pantin articulé : épaules, coudes, poignets, hanches, genoux, chevilles, positions en unités de R.
- Bras et jambes en tubes qui s'affinent ; au coude, aucun pli croisé.
- Bras devant le buste : la couleur du corps continue sous le bras, sans liseré blanc.
- Mains détaillées (`tools/art/mains.py`) : paume, quatre doigts et pouce construits, plis, ongles et jointures quand la main est assez grande ; poses ouverte (paume ou dos), poing, qui montre, détendue, posée à plat, poignée de main. Jamais de moufle. Le pouce est court et large, sa racine se fond dans la paume (contour ouvert), avec un coussinet, un pli d'articulation et un ongle posé sur le dessus : jamais un tube arrondi avec un ongle en capuchon au bout. À la taille des personnages, la main fait 1,25 R et garde ses doigts.
- Trois quarts : le côté qui s'éloigne est raccourci, le visage se décale vers le regard.
- Visage : yeux en tirets, sourcils et bouche qui portent l'émotion ; un petit nez sur le côté dès que la tête tourne, pour que le regard se lise ; zigzags pour la tension, goutte pour l'inquiétude, petit nuage d'expiration pour le soulagement.
- Assis : hanches au niveau de l'assise, cuisses à l'horizontale, pieds au sol, chaise derrière.

## Contrôle avant de montrer une image

1. Taille réelle, puis agrandi 4 fois : mains, visages, jonctions, objets.
2. Clair et sombre.
3. Lecteur neuf : un agent qui ne connaît pas le projet dit ce qu'il voit, et ce qui lui paraît faux.
