# Mode présentation

Adresses (toutes sous `#/presenter`, la lecture garde ses ancres simples) :

- `#/presenter` : écran de composition, les fiches rangées en modules à cocher.
- `#/presenter/<fiche>/<diapo>[/<étape>][?seul]` : diaporama. `plan` remplace `<diapo>` pour le plan général inséré avant une fiche. `?seul` : cette fiche seule, sans la séance gardée.
- `#/presenter/<fiche>` : la présentation de cette fiche seule (bouton « Présenter » d'une fiche en lecture).
- `#/presenter/orateur` : vue orateur, dans une seconde fenêtre.
- `#/presenter/imprimer` : une diapositive par page, A4 paysage.

`App.tsx` choisit entre la lecture et la présentation selon l'adresse. Les touches de lecture ne servent qu'en lecture.

## Choix techniques

- Mise en page fluide : `.slide` est un conteneur `container-type: size`, texte et marges en `cqw`, `cqh`, `cqmin` avec `clamp()`. Texte jamais sous 19 px réels. Aucune scène fixe mise à l'échelle.
- Mêmes données que la lecture : `Fiche.diapos`. Les puces se révèlent une à une selon `etapes` (`puces.slice(0, etape)`, tout visible à la dernière étape).
- Gabarits : `titre`, `idee` (première puce en grand), `liste`, `compare` (puces en deux moitiés, `colonnes` pour les titres), `schema`, `video`, `cas`. Le plan général est un gabarit interne.
- Média : `media.ref` désigne l'illustration de la fiche (`fiche.illustration.id`), la vidéo (`fiche.video.id`) ou un dessin de `src/art/` par son nom.
- Modules de l'écran de composition : `deck.ts`, `MODULES`. Les parties « contextes », « cas d'école » et « progresser » se reconnaissent à l'identifiant de la fiche (phase `transversal`), faute de champ dédié dans `Fiche`.
- Synchronisation des deux fenêtres : `BroadcastChannel`, états identiques non rejoués. Seuls des identifiants circulent. Ni minuteur ni durée.
- Mémoire sur l'appareil (`localStorage`, avec `try/catch`) : séance cochée et dernière position.
- Fiches d'essai `demo-*` : seulement en développement (`import.meta.env.DEV`), absentes de la version publiée.

## Essais

```
npx vite --port 5199 &
python3 tools/qa/presentation.py --url http://localhost:5199/
python3 tools/qa/tailles.py --url http://localhost:5199/ --vues "/presenter,/presenter/demo-gabarits/titre?seul" --tailles toutes
```

À vérifier à la main : télécommande réelle, deux écrans, veille, netteté sur projecteur.
