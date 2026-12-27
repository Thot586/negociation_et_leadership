import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 13, conclure : un engagement clair.
 *
 * Sources ouvertes le 18 décembre 2026 : Curhan, Elfenbein et Kilduff (2009), PubMed, enquête suivie sur un an ;
 * Curhan, Elfenbein et Xu (2006), 4 études (recherche/01) ; Schweitzer et coll. (2006), déjà dans la fiche 12.
 * Talevski et coll. (2020) et Gollwitzer et Sheeran (2006) : déjà vérifiées ; leur usage pour un accord négocié est une extension, notée C.
 */

const gestes: Geste[] = [
  {
    id: 'faire-redire',
    texte:
      'Avant de conclure, demander à l’autre de redire l’accord avec ses mots, point par point. Un « oui » seul ne montre pas ce qu’il a compris.',
    court: 'Faire redire l’accord, point par point.',
    preuve: 'C',
    sources: ['talevski-2020'],
  },
  {
    id: 'qui-quoi-quand',
    texte:
      'Pour chaque point, écrire qui fait quoi, et pour quand. Un plan qui dit quand et comment agir aide à passer à l’acte. Cela a été montré surtout pour des buts personnels. Pour tenir un accord, c’est une extension.',
    court: 'Qui fait quoi, pour quand, par écrit.',
    preuve: 'C',
    sources: ['gollwitzer-sheeran-2006'],
  },
  {
    id: 'ressenti',
    texte:
      'Demander : « Qu’est-ce qui vous convient dans cet accord ? Qu’est-ce qui vous gêne encore ? » Dans une étude sur des embauches, le ressenti sur l’accord prédit la satisfaction un an plus tard. Le salaire obtenu n’avait pas d’effet visible.',
    court: '« Qu’est-ce qui vous gêne encore ? »',
    preuve: 'C',
    sources: ['curhan-2009', 'curhan-2006'],
  },
  {
    id: 'promettre-tenir',
    texte:
      'Ne promettre que ce que vous pouvez tenir. Dans une expérience, une promesse suivie d’actes fiables a fait revenir la confiance plus vite.',
    court: 'Promettre seulement ce que je tiens.',
    preuve: 'C',
    sources: ['schweitzer-2006'],
  },
  {
    id: 'pour-les-siens',
    texte:
      'Aider l’autre à présenter l’accord à son équipe ou à sa famille. « Comment allez-vous l’expliquer chez vous ? » Un accord que l’autre ne peut pas défendre ne tient pas.',
    court: '« Comment l’expliquerez-vous chez vous ? »',
    preuve: 'D',
    sources: ['fisher-ury-patton-2011'],
    vitesse: 'complet',
  },
  {
    id: 'si-pas-tenu',
    texte:
      'Vous doutez qu’un point sera tenu ? Prévoir dans l’accord ce qui se passe alors. « Si le matériel n’arrive pas le 15, la commande passe chez l’autre fournisseur. » Ce n’est pas un procès : la clause ne joue que si le point n’est pas tenu.',
    court: 'Prévoir ce qui se passe si un point n’est pas tenu.',
    preuve: 'D',
    sources: ['fisher-ury-patton-2011'],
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
    titre: 'Un engagement clair',
    puces: ['Conclure la négociation.'],
    notes:
      'Un accord peut échouer après la poignée de main : chacun a compris autre chose, ou personne ne sait qui fait quoi. C’est un constat de praticiens.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Un accord clair, point par point',
    puces: ['Chaque point : qui, quoi, quand.', 'Un accord que l’autre peut défendre chez lui.'],
    etapes: 2,
    notes:
      'Un accord tient quand il est clair pour les deux, point par point. Et quand l’autre peut l’expliquer à son équipe ou à sa famille sans se sentir perdant.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Pour conclure',
    puces: [puce('faire-redire'), puce('qui-quoi-quand'), puce('ressenti'), puce('promettre-tenir')],
    etapes: 4,
    notes:
      'Premier geste : faire redire l’accord, point par point. Avec des patients, 20 études de qualité surtout moyenne ou faible l’ont testé. C’est une extension pour un accord négocié. Deuxième : écrire qui fait quoi, pour quand. Troisième : demander ce qui convient et ce qui gêne encore. Une enquête suivie sur un an montre que le ressenti prédit la satisfaction. Les chiffres obtenus n’ont pas d’effet visible. Quatrième : ne promettre que ce que vous tenez.',
  },
  {
    id: 'liste',
    gabarit: 'schema',
    titre: 'L’accord, redit et coché',
    media: { type: 'illustration', ref: 'accord-coche' },
    notes:
      'Cas fictif. Une réunion d’équipe sur le planning des fêtes. Trois points, chacun avec qui, quoi, quand. L’équipe redit chaque point, et la cadre coche. Un point reste flou : il est précisé avant de partir.',
  },
  {
    id: 'video-engagement',
    gabarit: 'video',
    titre: 'Un engagement clair, pas à pas',
    media: { type: 'video', ref: 'planning-des-fetes' },
    notes:
      'La vidéo dure moins d’une minute, sans son. D’abord, un oui de groupe : personne ne note rien, et le 24 au soir il manque une personne. Puis quatre étapes : relire qui fait quoi et pour quand, faire redire, demander ce qui gêne encore, écrire et dire quand le planning sera affiché. Le doute sur le 26 se règle en réunion. Le 24 au soir, Inès est là. Cas fictif.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour un accord important',
    puces: [puce('pour-les-siens'), puce('si-pas-tenu')],
    etapes: 2,
    notes:
      'Aidez l’autre à présenter l’accord à son équipe ou à sa famille. Un accord qu’il ne peut pas défendre chez lui sera remis en cause. Imaginez avec lui la critique la plus dure qu’il entendra, et sa réponse. Et si vous doutez qu’un point sera tenu, prévoyez dans l’accord ce qui se passe alors. Ces deux conseils viennent de Fisher, Ury et Patton, des praticiens.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'L’accord du samedi',
    puces: [
      '« Ce week-end » : dimanche soir, rien n’est fait.',
      '« Samedi avant midi : sol dégagé. Tu me redis ? »',
      'Lou redit, et propose dimanche matin.',
      'Dimanche, 11 h 30 : c’est fait.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Alix demande à Lou de ranger sa chambre ce week-end. Première version : la demande reste vague, et rien n’est fait. Seconde version : Alix précise quoi et pour quand, et demande à Lou de redire. Lou redit, et signale un travail le samedi. Ils choisissent dimanche matin, et c’est fait.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Faire redire, point par point.',
      'Qui, quoi, quand, par écrit.',
      'Demander ce qui gêne encore.',
      'Conclure sur un « oui » silencieux.',
      'Un accord oral, sans trace.',
      'Promettre plus que je ne peux tenir.',
    ],
    notes:
      'À faire : faire redire l’accord, point par point. Écrire qui fait quoi et pour quand. Demander ce qui gêne encore. À éviter : conclure sur un « oui » silencieux. Un accord oral, sans trace. Une promesse que vous ne pouvez pas tenir.',
  },
];

export const ficheEngagement: Fiche = {
  id: 'un-engagement-clair',
  titre: 'Un engagement clair',
  court: 'Conclure',
  volet: 'negociation',
  phase: 'conclure',
  essentiel: {
    idee: ['Un accord tient quand il est clair pour les deux, point par point.', 'Chaque point dit qui fait quoi, et pour quand.'],
    gestes,
  },
  illustration: {
    id: 'accord-coche',
    titre: 'L’accord, redit et coché avant de partir',
    contexte: 'Une équipe de soins se répartit les fêtes.',
    tableau: {
      coin: 'Qui',
      colonnes: ['Quoi', 'Quand', 'Redit'],
      lignes: [
        {
          intitule: 'Inès',
          cellules: [['la garde de nuit'], ['les 24 et 25 décembre'], ['oui']],
        },
        {
          intitule: 'Malo',
          cellules: [['la garde du soir'], ['le 31 décembre'], ['oui']],
        },
        {
          intitule: 'La cadre',
          cellules: [['l’affichage du planning'], ['demain à 9 h'], ['oui']],
        },
        {
          intitule: 'Personne encore',
          note: 'À régler avant de partir',
          cellules: [['la garde de nuit'], ['le 26 décembre'], ['pas encore']],
        },
      ],
    },
    repere: 'Chaque point dit qui fait quoi, et pour quand. Chacun redit le sien.',
    legende: 'Cas fictif. Faire redire : Talevski et coll., 2020. Plans précis : Gollwitzer et Sheeran, 2006.',
    conclusion: 'Un point flou se précise avant de partir.',
  },
  histoire: {
    munich: 'Aucun accord n’est conclu. À Fürstenfeldbruck, les neuf otages sont tués.',
    cuba: 'Le 28 octobre, le retrait des missiles est annoncé publiquement.',
    sources: ['bpb-2022', 'state-historian-cuba'],
  },
  video: {
    id: 'planning-des-fetes',
    src: 'videos/engagement-clair.mp4',
    poster: 'videos/engagement-clair.jpg',
    portrait: { src: 'videos/engagement-clair-portrait.mp4', poster: 'videos/engagement-clair-portrait.jpg' },
    title: 'Un engagement clair, point par point',
    // Repères recalés sur tools/art/videos/engagement_clair.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 3.5,
        label: 'Avant',
        title: 'Avant : un oui de groupe',
        lines: [
          'En réunion, l’équipe parle du planning des fêtes.',
          'La cadre : « Parfait, c’est réglé. » Tout le monde dit oui. Personne ne note rien.',
          'Le 24 au soir, il manque une personne pour la nuit.',
        ],
      },
      {
        t: 12,
        label: 'Relire',
        title: 'Étape 1 : relire qui fait quoi, pour quand',
        lines: ['La cadre relit et écrit au tableau : « Inès, nuits du 24 et du 25. Malo, le 31 au soir. »'],
      },
      {
        t: 20,
        label: 'Redire',
        title: 'Étape 2 : faire redire, point par point',
        lines: [
          'La cadre : « Inès, tu peux me redire tes dates ? »',
          'Inès redit ses nuits. Malo redit sa soirée. La cadre coche chaque ligne.',
        ],
      },
      {
        t: 29,
        label: 'Gêne',
        title: 'Étape 3 : demander ce qui gêne encore',
        lines: [
          'La cadre : « Qu’est-ce qui vous gêne encore ? »',
          'Inès : « Et la nuit du 26 ? Personne n’est noté. »',
          'La cadre prend la nuit du 26. Le doute est réglé tout de suite.',
        ],
      },
      {
        t: 38,
        label: 'Afficher',
        title: 'Étape 4 : écrire, afficher, dire quand',
        lines: ['La cadre : « Le planning sera affiché demain à 9 h. »'],
      },
      {
        t: 46,
        label: 'Après',
        title: 'Après : les fêtes sans trou',
        lines: [
          'Le 24 à 20 h, Inès est là, comme prévu. Le planning est affiché au poste de soins.',
          'Faire redire : étudié avec des patients, niveau C pour un accord. Qui fait quoi, pour quand : montré pour des buts personnels, niveau C.',
          'Demander ce qui gêne : une étude sur des embauches, niveau C.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'À la fin d’une réunion ou d’un accord.',
    etapes: [
      'Demander à l’autre de redire l’accord, point par point.',
      'Écrire qui fait quoi, et pour quand.',
      'Demander : « Qu’est-ce qui vous gêne encore ? »',
    ],
    bilan: 'Un point compris autrement est-il apparu ?',
  },
  lecture: [
    {
      id: 'point-par-point',
      titre: 'Un accord clair, point par point',
      resume: 'Qui fait quoi, pour quand. Redit par l’autre.',
      lines: [
        'À la fin d’une négociation, chacun croit avoir compris.',
        'Souvent, chacun a compris autre chose.',
        '**Trois questions par point**',
        'Qui fait quoi ? Pour quand ? Comment savoir que c’est fait ?',
        'Écrire la réponse aide à la relire ensemble. C’est un conseil de praticiens, Combalbert et Mery.',
        'Un point reste flou ? Le faire préciser tout de suite.',
        '**Faire redire**',
        'Demandez à l’autre de redire l’accord avec ses mots.',
        '« Pour vérifier que j’ai été clair, vous pouvez me redire ce qui est décidé ? »',
        'Avec des patients, faire redire les consignes aide dans 19 études sur 20.',
        'La qualité de ces études est surtout moyenne ou faible.',
        'Pour un accord négocié, ce geste n’a pas été testé.',
        '**Un plan précis**',
        'Des plans qui disent quand et comment agir aident à passer à l’acte.',
        'Une méta-analyse le montre pour l’atteinte de buts.',
        'Pour tenir un accord négocié, c’est une extension.',
      ],
      sources: ['talevski-2020', 'gollwitzer-sheeran-2006', 'combalbert-mery-2019'],
    },
    {
      id: 'ressenti',
      titre: 'Le ressenti après l’accord',
      resume: 'Le ressenti compte, en plus des chiffres.',
      lines: [
        'Quatre études ont décrit ce que les négociateurs retiennent, en plus du résultat.',
        'Ce qu’ils pensent du résultat. Ce qu’ils pensent d’eux-mêmes.',
        'La façon dont la discussion s’est passée. La relation avec l’autre.',
        'Une enquête a suivi des salariés un an après la négociation de leur embauche.',
        'Un bon ressenti prédit plus de satisfaction, et moins d’envie de partir.',
        'Le salaire obtenu, lui, n’a pas d’effet visible sur ces points.',
        'En pratique : avant de conclure, demandez ce qui convient et ce qui gêne encore.',
      ],
      sources: ['curhan-2006', 'curhan-2009'],
    },
    {
      id: 'promesse',
      titre: 'Promettre ce que vous tenez',
      resume: 'Une promesse suivie d’actes aide la confiance à revenir.',
      lines: [
        'Une promesse de changer accélère le retour de la confiance.',
        'Ce résultat vient d’une expérience de 262 personnes.',
        'La promesse y était suivie d’actes fiables.',
        'Ne promettez que ce que vous pouvez tenir, à la date dite.',
      ],
      sources: ['schweitzer-2006'],
    },
    {
      id: 'chez-lui',
      titre: 'Un accord que l’autre peut défendre chez lui',
      resume: 'Préparer avec l’autre ce qu’il dira à son équipe.',
      vitesse: 'complet',
      lines: [
        'L’autre va présenter l’accord à quelqu’un : une direction, une équipe, une famille.',
        'S’il ne peut pas le défendre, l’accord sera remis en cause.',
        '« Comment allez-vous l’expliquer à votre équipe ? »',
        '« Qu’est-ce qui vous aiderait à le présenter ? »',
        'Imaginez ensemble la critique la plus dure qu’il entendra, et sa réponse.',
        'Un doute sur un point ? Prévoyez dans l’accord ce qui se passe s’il n’est pas tenu.',
        'Ces conseils viennent de [[praticien|praticiens]], Fisher, Ury et Patton.',
      ],
      sources: ['fisher-ury-patton-2011'],
    },
  ],
  exemples: [
    {
      id: 'planning',
      contexte: 'equipe-soignante',
      titre: 'Le planning décidé à l’oral',
      situation: [
        'En réunion, l’équipe se met d’accord sur le planning des fêtes.',
        'Tout le monde dit oui.',
        'La réunion se termine vite, chacun repart à son poste.',
      ],
      maladroit: {
        lines: ['La cadre : « Parfait, c’est réglé. »', 'Personne ne note rien.'],
        suite: ['Le 24 au soir, deux infirmiers pensaient être de repos.', 'Il manque une personne pour la nuit.'],
      },
      reussi: {
        lines: [
          'La cadre : « Je relis. Inès, nuits du 24 et du 25. Malo, le 31 au soir. »',
          '« Inès, tu peux me redire tes dates ? »',
          'Inès redit. Malo redit.',
          'La cadre : « Le planning sera affiché demain à 9 h. Qu’est-ce qui vous gêne encore ? »',
          'Une infirmière signale un doute sur le 26 : il est réglé tout de suite.',
        ],
        suite: ['Le planning affiché correspond à ce que chacun a compris.', 'Les fêtes se passent sans trou.'],
      },
      debrief: [
        'Un « oui » de groupe cachait des compréhensions différentes.',
        'Faire redire et demander ce qui gêne a fait apparaître le doute sur le 26, à temps.',
      ],
    },
    {
      id: 'associes',
      contexte: 'startup',
      titre: 'Le partage entre associés',
      situation: [
        'Sam et son associée se mettent d’accord sur le partage des parts.',
        'L’accord se fait autour d’un café, dans la bonne humeur.',
      ],
      maladroit: {
        lines: ['Sam : « 60 pour moi, 40 pour toi, ça marche ? »', 'L’associée : « Ça marche. »'],
        suite: ['Un an plus tard, elle travaille plus que prévu.', 'Elle conteste le partage. Le désaccord dure des mois.'],
      },
      reussi: {
        lines: [
          'Sam propose de tout écrire le soir même.',
          'Les parts, le temps de travail de chacun, et ce qui se passe si l’un part.',
          'Sam : « Qu’est-ce qui te gêne encore ? »',
          'L’associée : « Si je travaille plus que prévu, je veux pouvoir en reparler. »',
          'Ils ajoutent un point : un bilan chaque année, avec un ajustement possible.',
        ],
        suite: ['Un an plus tard, le bilan a lieu.', 'Le partage est ajusté sans conflit.'],
      },
      debrief: [
        'L’accord oral laissait chacun avec sa version.',
        'La question sur ce qui gêne a fait apparaître un risque réel.',
        'Une date de bilan a rendu l’accord capable de changer sans dispute.',
      ],
    },
    {
      id: 'chambre',
      contexte: 'famille',
      titre: 'L’accord du samedi',
      situation: ['Lou a 16 ans.', 'Sa chambre déborde.', 'Alix, son parent, veut qu’elle soit rangée ce week-end.'],
      maladroit: {
        lines: ['Alix : « Tu rangeras ta chambre ce week-end. »', 'Lou : « Oui, oui. »'],
        suite: ['Dimanche soir, rien n’est fait.', 'Alix s’énerve, Lou répond : « J’allais le faire. »'],
      },
      reussi: {
        lines: [
          'Alix : « Samedi avant midi : le sol dégagé, le linge au panier. »',
          '« Tu me redis ce qui est convenu ? »',
          'Lou redit, puis ajoute : « Je peux le faire dimanche matin ? Samedi je travaille. »',
          'Alix : « D’accord, dimanche avant midi. »',
        ],
        suite: ['Dimanche, 11 h 30 : c’est fait.'],
      },
      debrief: [
        '« Ce week-end » laissait chacun avec son heure.',
        'Faire redire a fait apparaître une contrainte : le travail du samedi.',
        'Un accord précis, et adapté, a été tenu.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Au moment de conclure',
        faire: ['Faire redire l’accord, point par point.', 'Demander ce qui gêne encore.'],
        eviter: ['Conclure sur un « oui » silencieux.', 'Partir vite, soulagé.'],
      },
      {
        situation: 'Pour chaque point',
        faire: ['Écrire qui fait quoi, et pour quand.', 'Envoyer le résumé le jour même.'],
        eviter: ['Un accord oral, sans trace.', 'Des mots vagues : « bientôt », « ce week-end ».'],
      },
      {
        situation: 'Pour la suite',
        faire: ['Fixer une date de bilan.', 'Ne promettre que ce que vous tenez.'],
        eviter: ['Une promesse faite pour conclure vite.'],
      },
    ],
  },
  diapos,
};
