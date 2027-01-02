# Négociation et leadership

Un guide pratique pour négocier et diriger au quotidien.

Il s'appuie sur la recherche scientifique et sur l'expérience de terrain.
Il tient compte des différences entre cultures.

Pour chaque situation, vous trouverez :

- l'essentiel en quelques gestes ;
- des exemples concrets ;
- des exercices pour vous entraîner ;
- des vidéos ;
- les sources de chaque conseil.

Le guide est en construction.

Dr FENOHASINA T.J. Felicien, Psychiatre, Développeur d'application web

## Développement

```bash
npm install
npm run dev          # serveur de développement
npm run build        # contrôle des types, puis dist/
npm run build:single # un seul fichier HTML, dans dist-single/
npm run preview      # sert dist/ sur http://localhost:4173/
npm run check:text   # règles d'écriture et tiret cadratin
```

La publication sur GitHub Pages passe par `.github/workflows/deploy.yml`
(réglage unique : Settings, Pages, Source = GitHub Actions).

## Contrôles d'écran

Les scripts de `tools/qa/` viennent du skill `conception-site-web`. Ils demandent Python 3 et Playwright.
Lancer d'abord le site : `npm run build && npx vite preview --port 4173`.

```bash
# balayage continu des largeurs et des hauteurs (320 à 2560 px, 256 à 1440 px)
python3 tools/qa/balayage.py --vues "accueil,ecouter-et-verifier,glossaire,sources" --sortie qa/balayage
python3 tools/qa/balayage.py --vues "accueil,ecouter-et-verifier" --texte-200 --sortie qa/balayage-200
python3 tools/qa/balayage.py --vues "accueil,ecouter-et-verifier" --espacement --tactile --sortie qa/balayage-tactile

# une capture par famille d'écrans (téléphones, tablettes, portables, grands écrans)
python3 tools/qa/tailles.py --tailles toutes --vues "accueil,ecouter-et-verifier" --sortie qa/tailles
python3 tools/qa/tailles.py --tailles toutes --sombre --sortie qa/tailles-sombre

# lecture écran par écran, états des contrôles, éclairs au changement de vue
python3 tools/qa/ecran_suivant.py --vue ecouter-et-verifier --ouvrir "Tout ouvrir"
python3 tools/qa/etats.py --vues "accueil,ecouter-et-verifier"
python3 tools/qa/flash.py
```

Les captures vont dans `qa/`, ignoré par git.

## Licence

Textes sous [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr). Code, dessins et vidéos : tous droits réservés. Détail : [LICENCE.md](LICENCE.md).
