# Personnages 3D : où on en est

Arrêté le 18 décembre 2026 : personnages et scènes restent au feutre.
Seules les mains gardent le modèle 3D, rendu au trait de feutre (`mains.py`).
Ce fichier reste comme archive, si une scène en 3D devient un jour nécessaire.

## Ce qui marche

- Personnages Quaternius (CC0) habillés : haut et pantalon d'une seule pièce, ourlet droit, col rond net.
- Expressions par clés de forme : bouche, sourcils, regard, bouche qui s'ouvre.
- Postures par cinématique inverse, mains orientables (`orienter_main`), formes de main.
- Objets à leurs mesures : chaises, table, planche à pince, téléphone.
- Planche de référence : `python3 planche3d.py /tmp/planche3d out.png 20`, puis `assembler_planche3d.py`.
- Vignettes de la fiche 3 : `python3 fiches/ecouter_3d.py 24` (rendus dans `rendus3d/`).

## Ce qui reste, du plus visible au moins visible

1. Expressions encore discrètes : « Surpris », « Inquiet », « Pensif », « Soulagé ».
2. Pli en Y du pantalon à l'entrejambe ; fesses rondes qui ne s'écrasent pas sur une assise.
3. Fine fente sombre entre le col et la nuque, vue d'un peu haut.
4. Poignée de main : bouts de doigts qui frôlent la peau de l'autre main selon l'angle.
5. Peau irrégulière au poignet, dans la manchette.
6. Vignettes de la fiche 3 : geste de Sacha qui croise son corps (prendre l'autre bras) ; relire avec un lecteur neuf.

## Méthode de contrôle

- `trou2.py` / `trou3.py` (dans `/tmp/main3d`, à recréer) : aucun point de peau visible à travers le tissu.
- Planche regardée en taille réelle, puis lecteur neuf qui ne sait rien du projet.
