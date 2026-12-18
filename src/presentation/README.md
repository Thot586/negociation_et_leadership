# Mode présentation

Pas encore construit. Le bouton « Présenter » des fiches est inactif.

Décisions déjà prises, détaillées dans `recherche/08-technique-presentation.md` (sections 5 à 10 et « Proposition concrète ») :

- **Mise en page fluide** (option B) : la diapositive est un conteneur `container-type: size`.
  Texte, marges et médias en `cqw`, `cqh`, `cqmin` avec `clamp()`.
  Aucune scène fixe de 1920 x 1080 mise à l'échelle.
  Chaque diapositive doit tenir à tous les ratios, texte jamais sous 19 px réels.
- **Mêmes données que la lecture** : `Fiche.diapos` dans `src/content/types.ts`.
  Puces télégraphiques, phrases complètes dans `notes`.
- **Touches propres au mode** : un module de touches par mode, liste d'exceptions partagée avec la lecture.
  Les touches de lecture (`src/App.tsx`) ne servent qu'en lecture.
- **Où l'on en est**, toujours visible : fiche en cours, progression, fiches vues, comme en lecture.
- **Adresse stable** par diapositive : `#/p/<fiche>/<diapo>/<étape>`.

Arborescence prévue :

```
src/presentation/
  Presentation.tsx        entrée, plein écran, veille, thème projecteur
  Slide.tsx               conteneur fluide et gabarits de diapositive
  Overview.tsx            vue d'ensemble en grille
  Speaker.tsx             vue orateur : notes, suivante, minuteur
  BlackScreen.tsx
  usePresentationKeys.ts  touches et télécommande
  useChannel.ts           BroadcastChannel entre les deux fenêtres
  useWakeLock.ts, useFullscreen.ts, useIdleCursor.ts
```

Reste à décider : détails de la vue orateur, thème projecteur, version imprimée une diapositive par page.
