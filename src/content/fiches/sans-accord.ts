import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 7, négocier, avant : sans accord, et le pouvoir.
 *
 * Sources ouvertes le 18 décembre 2026 (résumés, PubMed ou éditeur) :
 * Magee, Galinsky et Gruenfeld (2007), 5 expériences ; Schaerer, Swaab et Galinsky (2015) ;
 * Galinsky et Mussweiler (2001), 3 expériences ; Brett, Pinkley et Jackofsky (1996), résumé seul.
 * Pinkley, Neale et Bennett (1994) : résumé introuvable, non cité.
 * Le pouvoir comme domination et le bluff sur une solution de rechange sont écartés.
 */

const gestes: Geste[] = [
  {
    id: 'ameliorer',
    texte:
      'Avant de négocier, lister ce que vous pouvez faire sans accord. Puis améliorer la meilleure. Un autre financeur, un autre candidat, une autre date. Avec une bonne [[solution-de-rechange|solution de rechange]], les négociateurs obtiennent plus.',
    court: 'Améliorer mon plan sans accord, avant.',
    preuve: 'C',
    sources: ['brett-pinkley-jackofsky-1996', 'magee-2007'],
  },
  {
    id: 'plan-faible',
    texte:
      'Plan sans accord faible ? Fixer votre premier chiffre à partir de votre but. En expérience, un plan faible fait demander moins qu’aucun plan.',
    court: 'Plan faible : partir de mon but, pas de lui.',
    preuve: 'B',
    sources: ['schaerer-2015'],
  },
  {
    id: 'plan-autre',
    texte:
      'Estimer ce que l’autre fera sans vous. Y penser vous protège de son premier chiffre.',
    court: 'Que fait l’autre sans moi ?',
    preuve: 'B',
    sources: ['galinsky-mussweiler-2001'],
  },
  {
    id: 'perdre',
    texte:
      'Vous demander : « Puis-je me permettre de perdre cet accord ? » La réponse honnête dit jusqu’où vous pouvez insister.',
    court: 'Puis-je me permettre de perdre ?',
    preuve: 'D',
    sources: ['fisher-ury-patton-2011'],
  },
  {
    id: 'faisable',
    texte:
      'Vérifier que votre plan sans accord tient vraiment : qui, quand, combien. Un plan imaginaire donne une fausse assurance.',
    court: 'Mon plan tient-il vraiment ? Qui, quand, combien.',
    preuve: 'D',
    sources: ['fisher-ury-patton-2011'],
    vitesse: 'complet',
  },
  {
    id: 'oser-ouvrir',
    texte:
      'Avec un bon plan sans accord, oser ouvrir et faire la première offre. En expérience, les personnes en position de force ouvrent plus. Elles en tirent un avantage.',
    court: 'Bon plan sans accord : oser ouvrir.',
    preuve: 'B',
    sources: ['magee-2007'],
    vitesse: 'complet',
  },
];

const parId = Object.fromEntries(gestes.map((g) => [g.id, g]));

/** Puce de diapositive tirée du geste : rien n'est écrit deux fois. */
const puce = (id: string) => `${parId[id].court} Preuve ${parId[id].preuve}.`;

const diapos: Diapo[] = [
  {
    id: 'titre',
    gabarit: 'titre',
    titre: 'Sans accord, et le pouvoir',
    puces: ['Négocier, avant la rencontre.'],
    notes:
      'Que ferez-vous si la négociation échoue ? La réponse fait une partie de votre pouvoir. Elle se prépare, sans servir de menace.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Le pouvoir se prépare avant',
    puces: ['Un bon plan sans accord permet de dire non.', 'Il se prépare avant la rencontre.'],
    etapes: 2,
    notes:
      'En négociation, le pouvoir dépend de ce que vous pouvez faire sans accord. Plus votre plan est bon, moins vous avez besoin de cet accord. Vous pouvez alors dire non à une mauvaise offre.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Avant d’entrer',
    puces: [puce('ameliorer'), puce('plan-faible'), puce('plan-autre'), puce('perdre')],
    etapes: 4,
    notes:
      'Premier geste : améliorer votre plan sans accord avant de négocier. Deuxième : si ce plan est faible, partir de votre but pour votre premier chiffre. Une série d’expériences montre qu’un plan faible fait demander moins qu’aucun plan. Troisième : estimer ce que l’autre fera sans vous. Quatrième : vous demander honnêtement si vous pouvez perdre cet accord.',
  },
  {
    id: 'avant-apres',
    gabarit: 'schema',
    titre: 'Un seul investisseur, puis trois pistes',
    media: { type: 'illustration', ref: 'plan-sans-accord' },
    notes:
      'Un cas fictif. Sam dirige une jeune entreprise. Au départ, un seul fonds est intéressé. Sans accord, l’entreprise ferme dans 4 mois : Sam ne peut rien refuser. Un mois avant la rencontre, Sam obtient un prêt d’honneur et contacte deux autres fonds. Sans accord, l’entreprise tient 7 mois. Sam peut refuser une clause injuste.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour un accord important',
    puces: [puce('faisable'), puce('oser-ouvrir')],
    etapes: 2,
    notes:
      'Vérifier que votre plan sans accord tient vraiment : qui le fait, quand, pour combien. Un plan imaginaire donne une fausse assurance. Avec un bon plan, osez ouvrir : dans des expériences, les personnes en position de force ouvrent plus, et en tirent un avantage.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'Les écrans du soir',
    puces: [
      'Menace : « Plus de téléphone pendant un mois ! »',
      'Jamais appliquée : la parole ne compte plus.',
      'Règle de la maison, dite calmement.',
      'Puis : « Qu’est-ce qui compte pour toi ? »',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Alix veut que Lou, 16 ans, pose son téléphone à 22 h. Première version : Alix menace de confisquer le téléphone un mois, puis ne le fait pas. La menace perd tout poids. Seconde version : Alix rappelle la règle de la maison, qui s’applique sans accord. Puis Alix demande ce qui compte pour Lou. Ils trouvent un arrangement pour le vendredi.',
  },
  {
    id: 'video-investisseur',
    gabarit: 'video',
    titre: 'Préparer ce que je ferai sans accord, pas à pas',
    media: { type: 'video', ref: 'seul-investisseur' },
    notes:
      'La vidéo dure une minute, sans son. D’abord, Sam n’a qu’une seule piste, et signe une clause qui lui coûte la direction. Puis quatre étapes. Lister ce que je ferai sans accord. Améliorer la meilleure option. Dire sa limite, sans menacer. Expliquer, sans brandir son plan. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Améliorer mon plan avant.',
      'Vérifier qu’il tient vraiment.',
      'Le garder comme repère.',
      'Bluffer sur un plan qui n’existe pas.',
      'Le brandir comme une menace.',
      'Laisser un plan faible fixer mon chiffre.',
    ],
    notes:
      'À faire : améliorer votre plan sans accord avant la rencontre. Vérifier qu’il tient : qui, quand, combien. Le garder comme repère pour dire non. À éviter : bluffer sur un plan qui n’existe pas. C’est un mensonge, et il se découvre. Brandir votre plan comme une menace. Laisser un plan faible fixer votre premier chiffre.',
  },
];

export const ficheSansAccord: Fiche = {
  id: 'sans-accord-et-pouvoir',
  titre: 'Sans accord, et le pouvoir',
  court: 'Sans accord',
  volet: 'negociation',
  phase: 'avant',
  essentiel: {
    idee: ['Votre pouvoir dépend de ce que vous ferez sans accord.', 'Améliorez ce plan avant la rencontre.'],
    gestes,
  },
  illustration: {
    id: 'plan-sans-accord',
    src: 'art/plan-sans-accord.svg',
    alt: 'Cas fictif d’une jeune entreprise, avant et après. Avant : un seul fonds intéressé. Sans accord, l’entreprise ferme dans 4 mois. Sam ne peut rien refuser. Après un mois de préparation : un prêt d’honneur de 50 000 euros et deux autres fonds contactés. Sans accord, l’entreprise tient 7 mois. Sam peut refuser une clause injuste.',
    legende: 'Cas fictif. Brett, Pinkley et Jackofsky, 1996. Magee et coll., 2007.',
    conclusion: 'Un meilleur plan sans accord permet de dire non.',
  },
  histoire: {
    munich: 'Sans accord, aucune unité prête : des décisions confuses, des forces mal préparées.',
    cuba: 'Sans accord, une [[quarantaine|quarantaine navale]]. Le mot blocus aurait supposé la guerre.',
    sources: ['oberloskamp-2022', 'state-historian-cuba'],
  },
  video: {
    id: 'seul-investisseur',
    src: 'videos/seul-investisseur.mp4',
    poster: 'videos/seul-investisseur.jpg',
    portrait: { src: 'videos/seul-investisseur-portrait.mp4', poster: 'videos/seul-investisseur-portrait.jpg' },
    title: 'Un seul investisseur : préparer ce que je ferai sans accord',
    // Repères recalés sur tools/art/videos/seul_investisseur.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 3.5,
        label: 'Avant',
        title: 'Avant : une seule piste',
        lines: [
          'Un seul fonds veut investir dans l’entreprise de Sam. Sa proposition contient une clause : le fonds pourra remplacer Sam à la direction.',
          'Sam : « J’aimerais retirer cette clause. » Le fonds : « C’est notre condition. »',
          'Sans autre piste, Sam signe. Un an plus tard, Sam perd la direction.',
        ],
      },
      {
        t: 13.5,
        label: 'Lister',
        title: 'Étape 1 : lister ce que je ferai sans accord',
        lines: ['Sans accord, l’entreprise ferme dans 4 mois. Sam liste les autres pistes : un prêt d’honneur, d’autres fonds.'],
      },
      {
        t: 22,
        label: 'Améliorer',
        title: 'Étape 2 : améliorer la meilleure option',
        lines: [
          'Sam obtient un prêt d’honneur de 50 000 euros. Sam contacte deux autres fonds : l’un demande un rendez-vous.',
          'Sans accord, l’entreprise tient maintenant 7 mois.',
        ],
      },
      {
        t: 31,
        label: 'Ma limite',
        title: 'Étape 3 : dire sa limite, sans menacer',
        lines: ['Sam : « Cette clause, je ne peux pas l’accepter. Le reste me convient. » Sam ne parle pas des autres fonds.'],
      },
      {
        t: 39.5,
        label: 'Expliquer',
        title: 'Étape 4 : expliquer, sans brandir son plan',
        lines: [
          'Le fonds : « Pourquoi ? » Sam : « Je veux mener le projet que je vous présente. »',
          'Le fonds : « Un siège d’observateur, à la place ? »',
        ],
      },
      {
        t: 48.5,
        label: 'Après',
        title: 'Après : Sam garde la direction',
        lines: [
          'La clause devient un siège d’observateur. Sam signe, et garde la direction.',
          'Une bonne solution de rechange : les négociateurs obtiennent plus, niveau C. Avec un plan solide, oser ouvrir : des expériences, niveau B. Vérifier que le plan tient vraiment : avis de praticiens, niveau D.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'Avant une négociation où vous avez peu de choix.',
    etapes: [
      'Lister ce qui sera fait si aucun accord n’est trouvé.',
      'Améliorer la meilleure option : un appel, une date, un chiffre.',
      'Noter ce que l’autre fera sans accord.',
    ],
    bilan: 'Pouviez-vous vous permettre de perdre cet accord ?',
  },
  lecture: [
    {
      id: 'plan',
      titre: 'Ce que vous ferez sans accord',
      resume: 'Lister les options, garder la meilleure, l’améliorer avant.',
      lines: [
        'Chaque négociation a une issue sans accord.',
        'Un autre poste. Un autre partenaire. Une autre date. Ou la règle qui s’applique déjà.',
        'Listez ces options, puis gardez la meilleure.',
        'C’est votre [[solution-de-rechange|solution de rechange]].',
        'Elle sert de repère : un accord moins bon qu’elle ne vaut pas la peine.',
        'Améliorez-la avant la rencontre.',
        '**Ce que montrent les études**',
        'Une étude de 1996 rapporte ce résultat, en [[simulation]].',
        'Avec une solution de rechange, les négociateurs obtiennent plus.',
        'Ils prennent aussi une plus grande part de ce qui est partagé.',
        'Avec en plus un but fixé d’avance, les accords échouent plus souvent.',
        'Une seule étude, en simulation : un résultat à confirmer.',
      ],
      sources: ['brett-pinkley-jackofsky-1996', 'fisher-ury-patton-2011'],
    },
    {
      id: 'plan-faible',
      titre: 'Un plan faible peut vous tirer vers le bas',
      resume: 'Sans plan, les personnes demandent plus qu’avec un plan faible.',
      lines: [
        'Avoir un petit plan semble toujours mieux que rien.',
        'Une équipe de chercheurs a testé cette idée.',
        'Les personnes avec un plan faible se sentent plus fortes.',
        'Pourtant, elles font des premières offres plus basses.',
        'Elles obtiennent moins que les personnes sans aucun plan.',
        'Le plan faible devient leur point de départ, et ce point de départ est bas.',
        'L’effet disparaît quand elles pensent à un point de départ plus haut.',
        'En pratique : fixez votre premier chiffre à partir de votre but.',
        'Votre plan faible sert seulement à savoir quand refuser.',
      ],
      sources: ['schaerer-2015'],
    },
    {
      id: 'autre',
      titre: 'Ce que l’autre fera sans vous',
      resume: 'Y penser protège de son premier chiffre.',
      lines: [
        'L’autre aussi a une issue sans accord.',
        'Un autre candidat ? D’autres clients ? Ou personne d’autre ?',
        'Dans trois expériences, la personne qui fait la première offre obtient plus.',
        'Cet avantage disparaît quand l’autre pense à autre chose que ce chiffre.',
        'Au plan sans accord de celui qui a ouvert. Ou à son prix limite. Ou à son propre but.',
        'Vous ne savez pas ce que l’autre fera sans accord ? Vous pouvez le lui demander.',
        '« Et si cet accord ne se fait pas, que ferez-vous ? »',
      ],
      sources: ['galinsky-mussweiler-2001'],
    },
    {
      id: 'pouvoir',
      titre: 'Le pouvoir, sans domination',
      resume: 'Un repère pour dire non, jamais une menace.',
      lines: [
        'Ici, le pouvoir veut dire : avoir moins besoin de cet accord que l’autre.',
        'Cinq expériences le montrent : en position de force, les personnes ouvrent plus volontiers.',
        'Elles font plus souvent la première offre, et cela leur donne un avantage.',
        'Deux usages du pouvoir sont écartés.',
        'Bluffer sur un plan qui n’existe pas : c’est un mensonge, et il se découvre.',
        'Brandir son plan comme une menace, pour faire céder.',
        'En famille ou avec un patient, la solution de rechange n’est pas de partir.',
        'C’est souvent la règle qui s’applique déjà, ou « reparlons-en demain ».',
      ],
      sources: ['magee-2007', 'fisher-ury-patton-2011'],
    },
  ],
  exemples: [
    {
      id: 'investisseur',
      contexte: 'startup',
      titre: 'Un seul investisseur',
      situation: [
        'Sam dirige une jeune entreprise de quatre personnes.',
        'Un seul fonds veut investir.',
        'Sa proposition contient une clause.',
        'Elle permet au fonds de remplacer Sam à la direction.',
      ],
      maladroit: {
        lines: [
          'Sam n’a pas d’autre piste. Sans accord, l’entreprise ferme dans 4 mois.',
          'Sam : « J’aimerais retirer cette clause. »',
          'Le fonds : « C’est notre condition. »',
          'Sam signe.',
        ],
        suite: ['Un an plus tard, le fonds utilise la clause.', 'Sam perd la direction de l’entreprise.'],
      },
      reussi: {
        lines: [
          'Un mois avant, Sam obtient un prêt d’honneur de 50 000 euros.',
          'Sam contacte deux autres fonds. L’un demande un rendez-vous.',
          'Sans accord, l’entreprise tient maintenant 7 mois.',
          'Sam : « Cette clause, je ne peux pas l’accepter. Le reste me convient. »',
          'Le fonds : « Pourquoi ? » Sam explique, sans parler des autres fonds.',
        ],
        suite: ['Le fonds remplace la clause par un siège d’observateur.', 'Sam signe, et garde la direction.'],
      },
      debrief: [
        'Sans autre piste, Sam ne pouvait pas refuser.',
        'Le prêt et les deux contacts ont changé ce qu’Sam pouvait dire.',
        'Sam n’a pas menacé : le plan a servi de repère, sans être brandi.',
      ],
    },
    {
      id: 'donnees',
      contexte: 'recherche',
      titre: 'Les données du partenaire',
      situation: [
        'Ana prépare une étude avec les données d’un hôpital partenaire.',
        'L’hôpital demande d’être coauteur de tous les articles de l’équipe.',
        'Ana trouve la demande trop large.',
      ],
      maladroit: {
        lines: [
          'Ana n’a regardé aucune autre source de données.',
          'Ana pense : « Sans eux, pas d’étude. »',
          'Ana accepte toutes les conditions.',
        ],
        suite: ['Les autres projets de l’équipe doivent associer l’hôpital.', 'Deux collègues se plaignent.'],
      },
      reussi: {
        lines: [
          'Avant, Ana étudie une base publique, moins précise.',
          'L’étude resterait possible, avec six mois de travail en plus.',
          'Ana : « J’ai une autre piste, moins précise. Je préfère travailler avec vous. »',
          '« Être coauteur des articles qui utilisent vos données, cela vous convient ? »',
        ],
        suite: ['L’hôpital accepte.', 'Les autres projets restent libres.'],
      },
      debrief: [
        'Sans plan étudié, la demande semblait impossible à discuter.',
        'Le plan était moins bon, mais réel. Il a permis de proposer une limite.',
        'Le dire avec respect a gardé la relation.',
      ],
    },
    {
      id: 'ecrans',
      contexte: 'famille',
      titre: 'Les écrans du soir',
      situation: [
        'Lou a 16 ans.',
        'Lou garde son téléphone jusqu’à minuit et se lève épuisé.',
        'Alix, son parent, veut que le téléphone soit posé à 22 h.',
      ],
      maladroit: {
        lines: [
          'Alix : « Si tu continues, plus de téléphone pendant un mois ! »',
          'Lou continue.',
          'Alix ne confisque rien.',
        ],
        suite: ['La semaine suivante, Lou ignore une nouvelle menace.', 'La parole d’Alix ne compte plus.'],
      },
      reussi: {
        lines: [
          'Alix rappelle calmement la règle de la maison : téléphones au salon à 22 h.',
          'Alix : « C’est la règle qui s’applique. Qu’est-ce qui compte pour toi, le soir ? »',
          'Lou : « Le vendredi, je joue en ligne avec mes amis. »',
          'Alix : « Le vendredi, minuit. Les autres soirs, 22 h. Ça te va ? »',
        ],
        suite: ['Lou accepte.', 'La règle tient, et Lou se sent entendu.'],
      },
      debrief: [
        'La menace était un plan qu’Alix n’appliquerait pas.',
        'La règle de la maison était le vrai plan sans accord.',
        'Dite sans menace, elle a laissé place à une vraie discussion.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Avant la rencontre',
        faire: ['Lister ce que vous pouvez faire sans accord.', 'Améliorer la meilleure option.'],
        eviter: ['Négocier avec une seule piste, sans le savoir.', 'Compter sur un plan imaginaire.'],
      },
      {
        situation: 'Pour fixer votre premier chiffre',
        faire: ['Partir de votre but.'],
        eviter: ['Partir d’un plan faible.'],
      },
      {
        situation: 'Pendant',
        faire: ['Penser à ce que l’autre fera sans vous.', 'Poser la question si vous ne savez pas.'],
        eviter: ['Bluffer sur un plan qui n’existe pas.', 'Brandir votre plan comme une menace.'],
      },
      {
        situation: 'En famille, avec un patient',
        faire: ['Rappeler la règle qui s’applique déjà.', 'Proposer d’en reparler plus tard.'],
        eviter: ['Menacer de partir ou de punir sans le faire.'],
      },
    ],
  },
  diapos,
};
