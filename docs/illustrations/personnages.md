# Personnages et teintes du guide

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
