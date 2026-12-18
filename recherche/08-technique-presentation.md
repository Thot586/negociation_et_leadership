# Technique : guide à lire et support projeté

Recherche du 18 décembre 2026. Les points marqués « vérifié » ont été lus dans la documentation citée pendant cette séance. Les points marqués « à revérifier » viennent de ma connaissance des outils et n'ont pas pu être rouverts : à tester avant de s'y fier.

## En bref

1. Un seul jeu de données, deux rendus : le mode lecture (défilement, texte complet) et le mode présentation (une diapositive à la fois, style télégraphique, notes complètes pour l'orateur). Les deux lisent le même fichier TypeScript.
2. Diapositive à taille fixe (1920 x 1080 par exemple) mise à l'échelle avec `transform: scale()`, comme reveal.js, plutôt qu'une mise en page fluide. Les formats non 16:9 se gèrent par des barres neutres et un contenu qui reste lisible, sans déformation.
3. Touches : reprendre le noyau de reveal.js et Slidev, en traitant Page suivante, Page précédente, point, F5 et Échap comme les télécommandes les envoient. La lecture normale au clavier reste intacte hors du mode présentation.
4. Vue orateur : fenêtre ouverte par `window.open`, synchronisée par `BroadcastChannel`. L'API Window Management est un plus facultatif, jamais une condition. L'API Presentation est à écarter.
5. Plein écran, écran noir, curseur masqué et Wake Lock sont simples et fiables. Les limites tiennent surtout à iPhone et aux navigateurs qui n'ont pas l'API Window Management.
6. Impression : un `@media print` propre pour la version document, et une page d'impression dédiée pour une diapositive par page (avec notes en option). Aucune bibliothèque de PDF côté navigateur.
7. Tests Playwright : touches, tailles d'écran, seconde fenêtre dans un même contexte de navigateur.

## 1. Ce que font les meilleurs outils

### Constats vérifiés

- **reveal.js.** Une vue orateur s'ouvre avec S, dans une fenêtre séparée : notes, aperçu de la diapositive suivante, minuteur écoulé (cliquable pour le remettre à zéro), heure réelle et rythme optionnel. Le rythme se règle par `defaultTiming`, `totalTime` ou `data-timing` par diapositive, avec un code de couleurs vert, rouge, bleu. Les notes se placent dans un `aside class="notes"` ou un attribut `data-notes`. Elles sont masquées au public par défaut. L'export PDF peut les inclure sur la diapositive ou sur une page séparée (`showNotes: "separate-page"`). Hors ligne, il faut un serveur local. Source : [revealjs.com/speaker-view](https://revealjs.com/speaker-view/). La configuration `keyboard` associe des codes de touche à des actions, une action peut être désactivée avec `null` : [revealjs.com/keyboard](https://revealjs.com/keyboard/).
- **Slidev.** F plein écran, flèche droite ou Espace pour avancer, gauche pour reculer, haut et bas pour passer d'une diapositive à l'autre, O vue d'ensemble, G aller à, D mode sombre. Le mode présentateur (adresse `/presenter`) propose trois mises en page et un « Screen Mirror ». Naviguer dans la vue orateur déplace toutes les autres pages ouvertes. La barre de navigation offre aussi un export navigateur et un PDF. Source : [sli.dev/guide/ui](https://sli.dev/guide/ui).
- La page `sli.dev/guide/presenter-mode` ne contient pas ces informations : je n'ai pas pu confirmer le mécanisme de synchronisation de Slidev depuis la documentation.

### À revérifier (connaissance, non rouvert)

- **reveal.js** : apparition progressive par la classe `fragment` (styles fade-in, fade-up, etc., ordre par `data-fragment-index`) ; vue d'ensemble avec Échap ou O ; écran noir avec B ou le point ; plein écran avec F ; adresse par diapositive avec `hash: true` (par exemple `#/3/1`) ; export PDF par `?print-pdf` puis impression du navigateur ; navigation tactile par glissement. La synchronisation de la vue orateur y repose sur `postMessage` entre fenêtres.
- **Spectacle** (Nearform, React) : composants `Deck`, `Slide`, `Appear`, `Notes`, mode présentateur et vue d'ensemble, thème, export par impression. Pertinent surtout comme exemple d'architecture React.
- **Shower** : minimaliste, un fichier HTML, chaque diapositive est une section, mise à l'échelle automatique, vue liste, mode plein écran, impression. Illustre la sobriété.
- **Impress.js** : transitions spatiales 3D, ludique, à écarter pour un guide professionnel.

### Ce qu'on reprend

Navigation clavier et tactile, adresse par diapositive, vue d'ensemble (grille), vue orateur avec notes, aperçu de la suivante et minuteur, écran noir, plein écran, révélation progressive limitée, export PDF.

### Ce qui est superflu

Transitions 3D et spatiales, dessin sur la diapositive (Slidev), mises en page de diapositives multiples dans la vue orateur, miroir d'un autre écran, enregistrement vidéo, thèmes interchangeables, bibliothèque de plugins, édition en direct. Aussi les diapositives imbriquées à deux dimensions de reveal.js : elles compliquent la télécommande et la lecture.

## 2. Touches des télécommandes

### Vérifié

Logitech R400, R700 et R800 envoient : Page suivante (PageDown) pour suivant, Page précédente (PageUp) pour précédent, F5 ou Échap en bascule pour démarrer ou quitter le diaporama, et le point (`.`) pour l'écran noir. Source : [support Logitech, codes HID](https://support.logi.com/hc/en-gb/articles/360023345333-HID-and-keyboard-codes-for-Logitech-R400-R700-and-R800-presenters). La page ne mentionne pas de bouton laser.

### À revérifier

Kensington et d'autres modèles envoient souvent les mêmes touches. Certains modèles Bluetooth envoient plutôt les flèches gauche et droite, ou haut et bas, ou Entrée. Quelques-uns émettent un clic de souris. Il faut donc accepter plusieurs jeux de touches. Un test avec la télécommande réelle de l'auteur reste indispensable. Un petit « testeur de touches » dans les réglages du mode présentation (affiche `key` et `code` de la dernière touche) aide à diagnostiquer sans développeur.

### Comment les gérer sans gêner la lecture

- Les touches de présentation ne sont captées que **dans le mode présentation**. En lecture normale, Page suivante, Espace et flèches gardent leur comportement natif (voir le piège du site existant plus bas).
- Ne jamais capter quand une touche est tapée dans un champ, avec Ctrl, Alt ou Méta, ou quand le focus est sur un contrôle qui utilise déjà cette touche (bouton, lien, menu, vidéo).
- Utiliser `event.key` pour les noms (`PageDown`, `.`, `b`) et non `keyCode`, obsolète. Éviter `event.code` pour les lettres : sur AZERTY, `KeyB` correspond au même emplacement physique mais la lettre diffère selon les dispositions.
- Le point `.` est sur la touche Maj du clavier français AZERTY (`;` sans Maj, `.` avec Maj). Seule la télécommande l'envoie directement. Prévoir donc B comme équivalent clavier, et le point pour la télécommande.
- Échap est déjà utilisé par le navigateur pour quitter le plein écran. Garder Échap pour : fermer un panneau, puis quitter la vue d'ensemble, jamais pour quitter le mode présentation s'il y a un panneau ouvert. Après sortie du plein écran par Échap, le navigateur consomme la touche : un second appui est nécessaire pour la logique de l'application.
- F5 recharge la page par défaut : l'intercepter (`preventDefault`) uniquement en mode présentation pour entrer en plein écran. En lecture normale, ne pas l'intercepter.
- Appui maintenu : ignorer `event.repeat` pour la navigation, afin qu'une télécommande qui répète ne saute pas trois diapositives.
- Anti-rebond léger (environ 120 ms) pour les télécommandes bon marché qui envoient la touche deux fois.

## 3. Vue orateur dans une seconde fenêtre

### Ce qui marche aujourd'hui

- **`BroadcastChannel`** : Baseline, disponible partout depuis mars 2022, même origine uniquement, les messages ne reviennent pas à l'expéditeur. Source vérifiée : [MDN BroadcastChannel](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel). Parfait pour synchroniser une fenêtre principale et une fenêtre orateur. Il faut des données simples (index de diapositive, étape de révélation, état de l'écran noir, horodatage du minuteur), jamais d'objet DOM.
- **`window.open`** : la fenêtre orateur s'ouvre par un clic de l'utilisateur (geste obligatoire, sinon le bloqueur de fenêtres l'empêche). L'adresse est la même application avec `#orateur` ou `?vue=orateur`. Chaque fenêtre charge le même code et lit la même adresse. Le positionnement est une demande, que le navigateur peut ignorer.
- Principe de synchronisation recommandé : un état partagé minuscule `{ index, etape, noir, depart }`. Chaque fenêtre l'applique à réception. La fenêtre qui change l'état l'émet. À l'ouverture, la nouvelle fenêtre envoie « bonjour », l'autre répond avec l'état courant. Sauvegarder aussi l'état dans `sessionStorage` pour survivre à un rechargement.
- Le minuteur ne se synchronise pas tic par tic : on partage l'heure de départ, chaque fenêtre calcule son propre affichage.

### API Window Management

Vérifié sur [MDN](https://developer.mozilla.org/en-US/docs/Web/API/Window_Management_API) et [Chrome pour les développeurs](https://developer.chrome.com/docs/capabilities/web-apis/window-management) : contexte sécurisé (HTTPS), expérimentale, non Baseline. `window.getScreenDetails()` ouvre une invite de permission (`window-management`) et renvoie la liste des écrans avec `left`, `top`, `width`, `height`, `isPrimary`, `label`. Chrome la propose depuis Chrome 100. `window.open` accepte `left` et `top` mais ne cible pas un écran : on calcule des coordonnées qui tombent sur l'écran voulu. `requestFullscreen({ screen })` permet d'afficher en plein écran sur un écran choisi. Les événements de changement d'écran ne portent pas les nouvelles données, il faut rappeler `getScreenDetails()`. Ne se polyfille pas.

Verdict : utile sous Chrome et Edge pour placer automatiquement la vue orateur sur l'écran du portable et le public en plein écran sur le projecteur. Firefox et Safari ne la proposaient pas à ma connaissance (à revérifier). Donc : fonction facultative, détectée par `'getScreenDetails' in window`, avec un repli simple : le présentateur déplace lui-même la fenêtre, puis appuie sur F. C'est aussi ce que font reveal.js et Slidev.

### API Presentation

Vérifié sur [MDN](https://developer.mozilla.org/en-US/docs/Web/API/Presentation_API) : expérimentale, non Baseline, HTTPS, conçue pour envoyer une page vers un écran distant (Chromecast, AirPlay, Miracast). Les écrans filaires passent par l'extension du bureau du système, déjà gérée par le système sans l'API. Les limites de disponibilité sont réelles. Verdict : écartée. L'extension de bureau en deux écrans, déjà gérée par le système, couvre le vrai usage.

### Limites à documenter

- Bloqueur de fenêtres : l'ouverture doit venir d'un clic ou d'une touche.
- Un navigateur qui isole le stockage par site peut empêcher la communication entre un onglet et une fenêtre ouverte depuis un autre site, mais pas entre deux fenêtres de la même origine.
- Sur téléphone et tablette, `window.open` d'une seconde fenêtre n'a pas de sens. Sur ces appareils, la vue orateur devient un simple panneau dans la même page, ou est masquée.
- Un fichier ouvert en `file://` n'est pas fiable : publier en HTTPS (GitHub Pages convient).

## 4. Plein écran, écran noir, curseur, veille

### Plein écran

- Vérifié sur [MDN Fullscreen API](https://developer.mozilla.org/en-US/docs/Web/API/Fullscreen_API) : l'entrée exige une activation transitoire (clic, touche), `fullscreenchange` signale les changements, `fullscreenerror` les échecs. MDN indique l'API comme non Baseline, car certains navigateurs très utilisés la gèrent mal.
- À revérifier : sur iPhone, Safari ne permet pas le plein écran d'un élément quelconque (il est réservé à la vidéo). Sur iPad il fonctionne. Donc : détecter `document.fullscreenEnabled`, masquer le bouton sinon, et garder une présentation « plein cadre » (position fixe, `100dvh`) qui fonctionne sans l'API.
- Appeler `document.documentElement.requestFullscreen()`, pas un sous-élément, pour que dialogues et vue d'ensemble restent affichés. Écouter `fullscreenchange` pour synchroniser l'état de l'interface, car l'utilisateur peut sortir avec Échap sans passer par l'application.
- `navigationUI` n'a pas pu être vérifié, ne pas en dépendre.

### Écran noir ou blanc

C'est un simple calque plein cadre dans l'application, pas une fonction du navigateur. B ou point : noir. W ou virgule : blanc (reveal.js et PowerPoint utilisent aussi ce principe). Une seconde pression ou une touche de navigation revient. Il faut `aria-hidden` sur le contenu masqué et une annonce « écran noir » pour les lecteurs d'écran. Sur le projecteur, le noir sert à reprendre la parole sans qu'on lise la diapositive. La vue orateur reste lisible.

### Curseur masqué

CSS : `cursor: none` sur la scène après environ 2 s sans mouvement de souris, et retour au mouvement. Ne jamais masquer le curseur hors du mode présentation. Les contrôles apparaissent au mouvement et disparaissent ensuite (`opacity`, sans changer la mise en page). Ne pas masquer si un menu est ouvert.

### Empêcher la veille

Vérifié sur [MDN Screen Wake Lock API](https://developer.mozilla.org/en-US/docs/Web/API/Screen_Wake_Lock_API) : Baseline 2025 (disponible depuis mars 2025 sur les appareils et navigateurs récents), HTTPS obligatoire. Le verrou est libéré par le système quand le document n'est plus visible ou que la batterie est trop faible. Il faut le redemander à chaque `visibilitychange` quand la page redevient visible. Écouter l'événement `release`. Vérifier `'wakeLock' in navigator`. Le verrou se demande dans la suite d'un geste utilisateur (entrée en présentation) et se libère à la sortie.

À noter : la documentation ne dit rien de la relation avec le plein écran. Le test réel sur le portable de l'auteur et le projecteur reste à faire.

## 5. Mise à l'échelle

### Option A : diapositive à taille fixe mise à l'échelle

Une scène de 1920 x 1080 px (16:9). Une fonction calcule `scale = Math.min(largeur / 1920, hauteur / 1080)` à partir de `visualViewport` ou du conteneur, puis `transform: scale(scale)` avec `transform-origin: top left` et un centrage. C'est la méthode de reveal.js (à revérifier pour les détails : il applique un `zoom` ou `transform` avec limites `minScale` et `maxScale`).

Avantages : composition identique partout, l'auteur contrôle exactement les illustrations et les proportions, le texte garde les mêmes rapports. Les diapositives imprimées sont fidèles. Simple à raisonner.

Pièges :
- Format différent de 16:9 : barres autour. Acceptable en 16:10 et 4:3 pour un projecteur. En portrait ou sur téléphone, la diapositive devient minuscule.
- Le texte se réduit avec l'échelle : sur un petit écran, 36 px de la scène devient 12 px réels. La règle de l'auteur (texte jamais sous 19 px) se vérifie par calcul : `taille réelle = taille scène x échelle`.
- Rendu flou possible sur les textes avec `transform` à échelle non entière : utiliser `will-change` avec prudence et tester. Les navigateurs récents rasterisent le texte transformé correctement, mais il faut le contrôler sur l'écran du projecteur.
- Les éléments interactifs (vidéo, formulaires) fonctionnent, mais les menus déroulants natifs ne sont pas mis à l'échelle. Garder les contrôles hors de la scène.
- Recalcul sur `resize`, rotation, plein écran, zoom du navigateur : `ResizeObserver` sur le conteneur.

### Option B : mise en page fluide avec unités de conteneur

La scène est un conteneur (`container-type: size`), le texte et les marges utilisent `cqw`, `cqh`, `cqmin`, avec `clamp()`. Les unités `cq*` sont Baseline depuis 2023 (à revérifier : Chrome 105, Safari 16, Firefox 110).

Avantages : le texte reste net, la mise en page s'adapte à tous les ratios, aucun JavaScript.

Pièges : la composition change selon le ratio, donc les illustrations se chevauchent ou laissent des vides. Le débordement de texte devient possible : il faut tester chaque diapositive à plusieurs ratios. Plus coûteux à valider à l'écran et à l'impression.

### Recommandation

Mode présentation : option A, avec trois ratios de référence et une règle de repli.
- 16:9 : scène 1920 x 1080 (projecteurs modernes).
- 16:10, 4:3 et ultra-large : même scène centrée, avec barres de la couleur du fond. Ne pas étirer.
- Fenêtre portrait ou étroite (téléphone) : ne pas afficher la scène réduite. Basculer sur le mode lecture, ou sur une mise en page empilée dérivée des mêmes données, avec texte à 19 px minimum.

Mode lecture : mise en page fluide classique. Pas de mise à l'échelle fixe. C'est le terrain de la règle de l'auteur : vrai responsive de 320 px à la 4K.

Le contenu de chaque diapositive doit être écrit pour tenir dans la scène : budget d'environ 6 lignes courtes ou 4 puces, un seul schéma. Un contrôle automatique (voir tests) mesure le débordement.

Utiliser `dvh` et `svh` plutôt que `vh` pour la hauteur des conteneurs mobiles, car la barre d'adresse change la hauteur visible.

## 6. Structurer les données pour deux modes

### Principe

Le contenu est écrit une seule fois, dans des fichiers typés. Chaque unité (fiche) contient les deux versions du texte. Le mode lecture affiche `lecture`, le mode présentation affiche `diapos`, la vue orateur affiche `notes`.

### Proposition de types

```ts
type Preuve = 'A' | 'B' | 'C' | 'D';

interface Bloc {
  id: string;
  /** Texte complet de la lecture, en FALC, avec [[glossaire]] */
  texte: string;
  /** Idem, version télégraphique pour l'écran projeté */
  court?: string;
  sources?: string[]; // identifiants de sources.ts
  preuve?: Preuve;
}

interface Diapo {
  id: string; // stable : sert d'adresse
  gabarit: 'titre' | 'idee' | 'liste' | 'compare' | 'schema' | 'video' | 'cas';
  titre: string;
  puces?: string[]; // télégraphique
  etapes?: number; // révélations progressives
  media?: { type: 'schema' | 'video'; ref: string; alt: string; legende: string };
  notes: string; // phrases complètes pour l'orateur
}

interface Fiche {
  id: string;
  titre: string;
  phase: 'avant' | 'pendant' | 'conclure' | 'apres' | 'socle';
  essentiel: Bloc;
  lecture: Bloc[]; // sections de la lecture
  exemples: Exemple[]; // repliés d'avance en lecture
  diapos: Diapo[]; // dérivées ou écrites à la main
}
```

### Règles

- Les diapositives ne sont pas toujours dérivées automatiquement des blocs de lecture. Un texte télégraphique s'écrit à la main (champs `puces`, `court`). Écrire deux versions évite des puces mal coupées.
- Identifiants stables et lisibles (`avant-ce-que-je-veux`, pas des numéros) : ils fixent l'adresse `#/fiche/diapo`, et les marque-pages ne cassent pas quand on réordonne.
- Un fichier de validation (script npm, lancé en CI) vérifie : chaque fiche a au moins une diapositive, chaque `notes` est renseigné, aucune puce de plus de 12 mots, aucune source inconnue, aucun tiret cadratin.
- Les notes contiennent les phrases complètes, les exemples, les sources en clair. Un export « version document » peut les réutiliser.
- Les `etapes` sont un nombre : la diapositive reçoit `etape` en état et affiche `puces.slice(0, etape)`. Plus simple que des fragments DOM.

## 7. Accessibilité du mode présentation

- **Annonces.** Une région `aria-live="polite"` visuellement masquée annonce « Diapositive 4 sur 18 : titre » à chaque changement. À la navigation, déplacer le focus sur le titre de la diapositive (`tabIndex={-1}`, `focus({ preventScroll: true })`), comme le site existant le fait pour le titre de vue. Éviter d'annoncer deux fois : choisir soit le focus, soit la région live, et tester avec NVDA et VoiceOver.
- **Focus.** Entrer en présentation déplace le focus dans la scène. Un piège de focus n'est utile que pour les dialogues (aide, vue d'ensemble) : en les fermant, rendre le focus à l'élément d'origine. Le contenu hors scène est rendu inerte avec l'attribut `inert`. Quitter la présentation redonne le focus au bouton d'entrée.
- **Repères.** Chaque diapositive est une région étiquetée (`role="group"` avec `aria-roledescription="diapositive"` et `aria-label="4 sur 18"`). Une barre de progression avec `role="progressbar"` ou un simple texte « 4 / 18 » visible.
- **Mouvement réduit.** `@media (prefers-reduced-motion: reduce)` : transitions coupées ou remplacées par un fondu très court, pas de défilement doux, pas de parallaxe. Le site existant le fait déjà pour ses transitions de vue et son défilement.
- **Contraste au vidéoprojecteur.** Un projecteur écrase les contrastes et les couleurs claires. Viser au moins 7:1 (niveau AAA de WCAG) pour le texte, pas seulement 4,5:1. Éviter le gris moyen sur fond blanc et le texte fin. Prévoir un thème « projecteur » à contraste renforcé : fond clair uni ou fond sombre uni, sans dégradé sous le texte, encre noire ou presque, tailles généreuses. Les couleurs ne portent jamais seules le sens (ajouter forme, texte ou icône). Le thème sombre se teste en pièce éclairée : sur beaucoup de projecteurs, il est moins lisible que le clair.
- **Clavier et tactile.** Tous les boutons à 44 px minimum, tous accessibles au clavier. Un geste de glissement ne doit jamais être la seule voie : prévoir des boutons précédent et suivant.
- **Vidéo.** Sous-titres, texte alternatif des schémas (déjà exigé par la règle des illustrations autonomes), pas de lecture automatique avec son.
- **Clignotements.** Aucun, y compris le minuteur : pas d'alerte qui clignote.

## 8. Impression et export PDF

### Version document du guide

CSS `@media print` : mise en page de lecture, sans barre de navigation, avec exemples dépliés, adresses des liens affichées en note ou en bibliographie, sauts de page avant chaque fiche (`break-before: page`), titres jamais isolés en bas de page (`break-after: avoid`), schémas non coupés (`break-inside: avoid`). Règle `@page` avec marges et format A4. Le site existant a déjà `src/styles/print.css`, à réutiliser comme base. Couleurs : `print-color-adjust: exact` pour garder les aplats pastel au besoin.

### Une diapositive par page

Deux approches.
1. **Route d'impression dédiée** (`#/imprimer` ou `?impression`) qui rend toutes les diapositives l'une après l'autre, chacune dans une scène 1920 x 1080 réduite à la page, avec `@page { size: 297mm 167mm; margin: 0 }` pour un format 16:9 à l'écran. Chaque diapositive a `break-after: page`. Option « avec notes » : page A4 portrait, diapositive réduite en haut, notes en dessous. C'est ce que fait reveal.js avec `?print-pdf` et `showNotes: "separate-page"` (vérifié pour l'option, voir la source de la vue orateur).
2. Un export par Playwright/Chromium (`page.pdf`) lancé à la construction pour fournir un PDF téléchargeable. Avantage : fidélité, indépendance du navigateur du lecteur. Inconvénient : l'étape de construction.

Recommandation : approche 1 pour que le lecteur imprime lui-même, plus un PDF généré en CI par Playwright pour le téléchargement. Les deux partagent le même rendu. À contrôler : polices chargées avant impression (`document.fonts.ready`), images et vidéos remplacées par une image de couverture, éléments interactifs cachés.

À revérifier : le format de page personnalisé par `@page size` est bien respecté par Chrome, moins par Firefox et Safari. Prévoir A4 paysage en repli.

## 9. Transitions

Vérifié : les transitions de vue dans le même document sont Baseline depuis le 14 octobre 2025 (Firefox 144 a complété les trois moteurs). Source : [web.dev](https://web.dev/blog/same-document-view-transitions-are-now-baseline-newly-available). Les transitions entre documents ne sont pas confirmées par cette page : ne pas s'y appuyer. Le site existant les utilise déjà avec détection `document.startViewTransition` et coupure en mouvement réduit.

Ce qui est sobre et professionnel :
- Un fondu enchaîné court (150 à 250 ms) entre diapositives, ou un léger glissement horizontal de 24 px avec fondu, dans le sens du parcours (suivant ou précédent). C'est ce que le site existant fait pour ses vues.
- Seulement `transform` et `opacity`. Pas de flou, pas de rotation, pas de cube, pas de zoom.
- Les révélations progressives : fondu et petit décalage vertical (8 à 12 px), 150 ms.
- Respect de `prefers-reduced-motion`, plus un réglage dans l'interface « sans animation » pour les salles où l'ordinateur est lent.
- Toujours un repli sans l'API : le changement s'applique directement. Ne jamais bloquer la navigation en attendant la fin de l'animation, surtout avec une télécommande qui envoie plusieurs appuis. Si on appuie pendant une transition, sauter la transition.
- Avec React 19 : `document.startViewTransition(() => flushSync(...))` comme dans le `useRouter` existant, pour que l'état soit mis à jour avant la capture de la nouvelle image.

Pour la lecture (mode défilement) : pas de transition, hormis le défilement doux déjà géré et coupé en mouvement réduit.

## 10. Tests avec Playwright

Les noms de touches utilisables dans `keyboard.press` sont vérifiés : `PageDown`, `PageUp`, `ArrowRight`, `ArrowLeft`, `Escape`, `Enter`, `F1` à `F12`, `Home`, `End`, les lettres et les combinaisons avec `+`. Source : [Playwright, Keyboard](https://playwright.dev/docs/api/class-keyboard). Les points suivants viennent de ma connaissance de Playwright (à revérifier à l'installation).

- **Touches.** `page.keyboard.press('PageDown')` puis vérifier l'adresse et le titre affiché. Écrire un test par touche de la liste retenue, un test de non-capture en mode lecture, un test de non-capture dans un champ.
- **Tailles d'écran.** `page.setViewportSize` ou des projets Playwright par appareil (`devices['iPhone 13']`, `devices['iPad Pro 11']`). Parcourir : 320 x 568, 375 x 667, 667 x 375, 768 x 1024, 1024 x 768, 1280 x 720, 1366 x 768, 1440 x 900, 1920 x 1080, 2560 x 1080 (ultra-large), 3840 x 2160. À chaque taille : aucun défilement horizontal, texte jamais sous 19 px, zones cliquables d'au moins 44 px, aucune diapositive qui déborde de la scène.
- **Débordement de diapositive.** Un test par diapositive : comparer `scrollHeight` et `clientHeight` du contenu, après mise à l'échelle. C'est le contrôle principal du style télégraphique.
- **Vue orateur.** Un seul `BrowserContext` partage l'origine : `const orateur = await context.newPage()` ou `page.waitForEvent('popup')` après le clic qui exécute `window.open`. Les deux pages partagent le canal. Naviguer dans l'une, vérifier l'autre. Le blocage des fenêtres contextuelles n'agit pas en test, donc il se contrôle aussi à la main.
- **Plein écran.** `requestFullscreen` fonctionne en Chromium headless mais pas toujours en Firefox et WebKit : tester `fullscreenchange` dans Chromium, et vérifier le repli plein cadre pour les autres.
- **Mouvement réduit et thèmes.** `page.emulateMedia({ reducedMotion: 'reduce', colorScheme: 'dark' })`.
- **Impression.** `page.emulateMedia({ media: 'print' })` et `page.pdf()` pour compter les pages : une diapositive par page, le nombre de pages égal au nombre de diapositives.
- **Captures.** `toHaveScreenshot()` sur quelques diapositives clés et trois tailles, avec seuil bas.
- **Accessibilité.** `@axe-core/playwright` sur chaque gabarit de diapositive, en thème clair, sombre et projecteur.
- **Fonctions non testables par Playwright** : la télécommande réelle, la veille de l'appareil, l'API Window Management sur deux vrais écrans, la netteté du texte sur un vrai projecteur. À prévoir dans une liste de contrôle manuelle avant chaque présentation.

## Proposition concrète

### Touches retenues (mode présentation)

| Action | Touches |
|---|---|
| Suivant | Page suivante, flèche droite, flèche bas, Espace, Entrée |
| Précédent | Page précédente, flèche gauche, flèche haut, Maj + Espace |
| Première, dernière | Début, Fin |
| Écran noir | B ou point |
| Écran blanc | W |
| Plein écran | F, et F5 depuis la télécommande |
| Vue d'ensemble | O (ou Échap quand aucun panneau n'est ouvert) |
| Vue orateur | S |
| Aller à une diapositive | G puis numéro, Entrée |
| Notes visibles sur la diapositive | N |
| Retour à la lecture | Échap quand rien d'autre n'est ouvert |
| Aide des touches | ? |

Hors mode présentation, seulement : Entrée, flèche droite, Espace, Page suivante pour descendre d'un écran, comme sur le site existant. Aucune de ces touches ne capte quand le focus est dans un champ, sur une vidéo, un bouton ou un lien.

### Architecture des composants

```
src/
  content/              fiches.ts, sources.ts, glossaire.ts (données typées)
  presentation/
    Presentation.tsx    entrée, plein écran, veille, thème projecteur
    Scene.tsx           scène 1920x1080 mise à l'échelle
    Slide.tsx           gabarits de diapositive
    Overview.tsx        vue d'ensemble en grille
    Speaker.tsx         vue orateur : notes, suivante, minuteur
    BlackScreen.tsx
    usePresentationKeys.ts   touches et télécommande
    useChannel.ts       BroadcastChannel et état partagé
    useWakeLock.ts, useFullscreen.ts, useIdleCursor.ts
  reading/              lecture au défilement, hérité du site existant
  print/                PrintDeck.tsx (une diapositive par page), PrintDoc.tsx
  lib/                  paging.ts (lecture), scale.ts, announce.ts
```

État de la présentation : un petit réducteur `{ fiche, diapo, etape, noir, vueOrateur }`, relié à l'adresse (`#/p/<fiche>/<diapo>/<etape>`). Une seule source de vérité, lue et écrite par les deux fenêtres via le canal.

### Ce qu'on reprend du site existant

- `useRouter` : adresse par ancre, retour du navigateur qui rétablit la position, transition de vue avec détection et coupure en mouvement réduit, focus sur le titre à l'arrivée.
- `paging.ts` : la lecture écran par écran en mode lecture, tel quel.
- La liste de garde `typing`, `.video`, menus ouverts avant de capter une touche.
- `NavBar` : la barre fixe opaque et le sommaire par parties, l'indicateur de progression, le menu de thème avec `useOutside` et `menuKeys`.
- `print.css` comme base de la version document.
- Les jetons de couleur, thèmes clair et sombre, cibles de 44 px, texte à 19 px minimum.

### Ce qu'on améliore

- **Séparation des modes.** Dans `App.tsx`, les touches de lecture sont globales. Page suivante, Espace et Entrée sont toujours captés hors de quelques exceptions. Mieux : un module de touches par mode, activé selon le mode, avec une liste d'exceptions partagée.
- **Un vrai mode présentation** (scène, vue d'ensemble, vue orateur, notes, minuteur, écran noir, plein écran, veille) : absent du site existant. Dans `App.tsx`, le plein écran désactive même les touches (`document.fullscreenElement` fait sortir tôt), ce qui est l'inverse de ce qu'il faut en présentation.
- **Accessibilité** : annonces de diapositive, `inert`, thème projecteur.
- **Télécommande** : `event.repeat`, anti-rebond, testeur de touches.
- **Adresse stable** par diapositive et par étape.
- **Données** : `lecture` et `diapos` séparées, avec validation en CI.
- **Tests Playwright** : le site existant a le script de contrôle de texte, mais pas de test de touches ni de tailles dans ce que j'ai lu.

### Pièges à éviter

1. Capter Page suivante et Espace partout : on casse la lecture normale, le lecteur d'écran et la navigation au clavier. Limiter au mode présentation.
2. Dépendre de l'API Window Management ou Presentation : non Baseline, HTTPS, permission, absentes dans certains navigateurs. Toujours un repli manuel.
3. Compter sur le plein écran sur iPhone : prévoir le plein cadre.
4. Oublier de redemander le Wake Lock après un changement d'onglet.
5. Échap qui fait deux choses : plein écran puis fermeture. Définir l'ordre et le tester.
6. Mettre à l'échelle sans plancher de taille de texte : sur petit écran, bascule en lecture.
7. Transitions qui bloquent la navigation par télécommande.
8. Notes de l'orateur qui fuient dans la version projetée ou dans l'impression publique : l'option « avec notes » doit être explicite, et les notes absentes du DOM de la vue publique quand elles ne sont pas affichées.
9. Fenêtre orateur ouverte hors geste utilisateur, bloquée par le navigateur.
10. Texte de diapositive qui déborde : se contrôle par un test automatique, pas à l'œil.
11. Thème sombre projeté dans une salle éclairée : prévoir un thème projecteur à fort contraste et le tester sur le vrai projecteur.
12. Tiret cadratin dans le contenu ou le code : le contrôle de texte du dépôt doit couvrir aussi les diapositives et les notes.

## Sources consultées (ouvertes pendant cette séance)

- reveal.js, vue orateur : https://revealjs.com/speaker-view/
- reveal.js, clavier : https://revealjs.com/keyboard/
- Slidev, interface et raccourcis : https://sli.dev/guide/ui
- MDN, BroadcastChannel : https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel
- MDN, Window Management API : https://developer.mozilla.org/en-US/docs/Web/API/Window_Management_API
- Chrome pour les développeurs, Window Management : https://developer.chrome.com/docs/capabilities/web-apis/window-management
- MDN, Presentation API : https://developer.mozilla.org/en-US/docs/Web/API/Presentation_API
- MDN, Fullscreen API : https://developer.mozilla.org/en-US/docs/Web/API/Fullscreen_API
- MDN, Screen Wake Lock API : https://developer.mozilla.org/en-US/docs/Web/API/Screen_Wake_Lock_API
- web.dev, transitions de vue dans le même document : https://web.dev/blog/same-document-view-transitions-are-now-baseline-newly-available
- Logitech, codes de touches des R400, R700, R800 : https://support.logi.com/hc/en-gb/articles/360023345333-HID-and-keyboard-codes-for-Logitech-R400-R700-and-R800-presenters
- Playwright, Keyboard : https://playwright.dev/docs/api/class-keyboard

Non confirmées dans cette séance : mécanisme de synchronisation de Slidev, documentation de Spectacle, Shower et Impress, support de l'API Window Management hors Chromium, comportement du plein écran sur iPhone, support précis des unités de conteneur, comportement de `@page size` selon le navigateur, détails de Playwright hors liste de touches, modèles de télécommandes autres que Logitech.
