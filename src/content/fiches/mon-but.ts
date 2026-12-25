import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 6, négocier, avant : mon état et ce que je veux vraiment.
 *
 * Sources ouvertes le 18 décembre 2026 : Galinsky, Mussweiler et Medvec (2002) par PubMed (résumé, 3 expériences) ;
 * Hossiep, Harnack et Bürkner (prépublication, 32 études, 180 effets) en texte intégral ;
 * Zetik et Stuhlmacher (2002) : résumé lu, recherche/01-negociation-science.md.
 * Le but ambitieux augmente la part de chacun, sans effet mesuré sur le résultat commun (Hossiep).
 * Seuil et solution de rechange : idée de praticiens, citée avec ses auteurs.
 */

const gestes: Geste[] = [
  {
    id: 'mon-etat',
    texte:
      'Avant la rencontre, repérer votre état. Trop agité, prêt à réfléchir, ou éteint ? Si besoin, d’abord redescendre ou vous relancer. La [[fenetre-de-tolerance|fenêtre de tolérance]], une image venue de la clinique, aide à se repérer.',
    court: 'Repérer mon état avant d’entrer.',
    preuve: 'D',
    sources: ['nordanger-braarud-2014'],
  },
  {
    id: 'viser-haut',
    texte:
      'Fixer un but ambitieux, par écrit. Un but difficile rapporte plus qu’un but facile ou flou.',
    court: 'Un but ambitieux, par écrit.',
    preuve: 'A',
    sources: ['zetik-stuhlmacher-2002', 'hossiep-2020'],
  },
  {
    id: 'seuil',
    texte:
      'Écrire votre [[seuil]] : le résultat le plus bas que vous acceptez. Il dépend de votre [[solution-de-rechange|solution de rechange]], votre plan sans accord. Fisher, Ury et Patton mettent en garde contre une limite trop rigide : ils comparent chaque offre à la solution de rechange.',
    court: 'Écrire mon seuil, et mon plan sans accord.',
    preuve: 'D',
    sources: ['fisher-ury-patton-2011'],
  },
  {
    id: 'demande-besoin',
    texte:
      'Séparer ce que vous demandez de ce dont vous avez besoin. « Je demande le 1er janvier. » « J’ai besoin d’une soirée avec ma fille pendant les fêtes. » Le besoin ouvre plus de solutions que la demande.',
    court: 'Ma demande, puis mon vrai besoin.',
    preuve: 'D',
    sources: ['fisher-ury-patton-2011'],
  },
  {
    id: 'but-pendant',
    texte:
      'Pendant la discussion, garder votre but en tête, plus que votre seuil. En [[simulation]], les personnes centrées sur leur but obtiennent plus.',
    court: 'Pendant : penser au but, plus qu’au seuil.',
    preuve: 'B',
    sources: ['galinsky-mussweiler-medvec-2002'],
    vitesse: 'complet',
  },
  {
    id: 'seuil-apres',
    texte:
      'Après l’accord, comparer le résultat à votre seuil, et à votre but. Centré sur le but, un bon accord peut décevoir. Dans une expérience, relire le seuil rend la satisfaction.',
    court: 'Après : comparer aussi au seuil.',
    preuve: 'C',
    sources: ['galinsky-mussweiler-medvec-2002'],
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
    titre: 'Mon état et ce que je veux vraiment',
    puces: ['Négocier, avant la rencontre.'],
    notes:
      'Avant de négocier, deux choses à préparer. Votre état, pour arriver prêt à réfléchir. Ce que vous voulez vraiment, écrit sur une feuille.',
  },
  {
    id: 'munich',
    gabarit: 'schema',
    titre: 'Munich, septembre 1972',
    media: { type: 'illustration', ref: 'frise-munich' },
    notes:
      'En ouverture, une prise d’otages. Le 5 septembre 1972, huit membres de Septembre noir entrent dans le village olympique de Munich. Onze membres de l’équipe d’Israël et un policier sont tués. Les historiens relèvent un manque à chaque étape : ni plan de crise, ni négociateur formé, les mêmes responsables qui parlent et décident, une ruse sans les moyens de la mener, des questions restées trop longtemps sans réponse. Chaque fiche du cycle reprend une de ces étapes, avec Cuba 1962 en regard. Un cas historique illustre : il ne prouve pas.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Savoir ce que je veux',
    puces: ['Un but ambitieux rapporte plus.', 'Un seuil écrit protège d’un mauvais accord.'],
    etapes: 2,
    notes:
      'Les négociateurs qui ont un but ambitieux obtiennent plus que ceux qui ont un but facile. Une méta-analyse le montre. Le seuil, lui, vient des praticiens : en dessous, votre solution de rechange vaut plus que l’accord.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Avant d’entrer',
    puces: [puce('mon-etat'), puce('viser-haut'), puce('seuil'), puce('demande-besoin')],
    etapes: 4,
    notes:
      'Premier geste : repérer votre état, et redescendre si besoin. Deuxième : écrire un but ambitieux. Deux méta-analyses soutiennent ce geste, niveau A. Troisième : écrire votre seuil, et ce que vous ferez sans accord. C’est un conseil de praticiens, niveau D. Quatrième : séparer votre demande de votre besoin, niveau D.',
  },
  {
    id: 'feuille',
    gabarit: 'schema',
    titre: 'Trois lignes sur une feuille',
    media: { type: 'illustration', ref: 'trois-reperes' },
    notes:
      'Un exemple fictif. Yaël négocie son salaire dans une jeune entreprise. Son but : 48 000 euros par an. Son seuil : 44 000 euros. Sans accord, elle garde son poste actuel, à 42 000 euros, loin de chez elle. Le seuil se place au-dessus de la solution de rechange, car le nouveau poste a d’autres atouts.',
  },
  {
    id: 'pendant-apres',
    gabarit: 'liste',
    titre: 'Pendant, puis après',
    puces: [puce('but-pendant'), puce('seuil-apres')],
    etapes: 2,
    notes:
      'Trois expériences d’une même équipe. Les négociateurs centrés sur leur but obtiennent plus que ceux centrés sur leur seuil. Mais ils sont moins satisfaits de leur résultat. Dans la troisième, leur rappeler leur seuil après l’accord rend la satisfaction.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'Le salaire de Yaël',
    puces: [
      'But : 48 000 €. Seuil : 44 000 €.',
      'Accord à 46 000 € : Yaël est déçue.',
      'Elle relit son seuil : 2 000 € au-dessus.',
      'Elle signe, satisfaite.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Yaël obtient 46 000 euros. Elle pensait à son but, 48 000, et se sent déçue. Elle relit sa feuille. Son seuil était 44 000 euros. Elle a 2 000 euros de plus que son minimum. Elle signe, satisfaite.',
  },
  {
    id: 'video-salaire',
    gabarit: 'video',
    titre: 'Le salaire de Yaël, pas à pas',
    media: { type: 'video', ref: 'salaire-yael' },
    notes:
      'La vidéo dure une minute, sans son. D’abord, Yaël n’a rien écrit et accepte la première offre. Elle apprend ensuite qu’un collègue gagne plus. Puis quatre étapes. La veille, elle écrit un but ambitieux, son seuil et son plan sans accord. Pendant l’entretien, elle garde son but en tête et donne ses raisons. Après, elle relit son seuil : l’accord est au-dessus. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'But et seuil écrits avant.',
      'Dire mon besoin, pas seulement ma demande.',
      'Comparer l’accord à mon seuil.',
      'Entrer sans chiffre en tête.',
      'Un seuil inventé sur le moment.',
      'Juger l’accord sur mon seul but.',
    ],
    notes:
      'À faire : écrire votre but et votre seuil avant la rencontre. Dire votre besoin, pas seulement votre demande. Après l’accord, le comparer à votre seuil. À éviter : entrer sans chiffre en tête. Fixer votre seuil sous la pression du moment. Juger l’accord sur votre seul but.',
  },
];

export const ficheMonBut: Fiche = {
  id: 'mon-etat-et-mon-but',
  titre: 'Mon état et ce que je veux vraiment',
  court: 'Ce que je veux',
  volet: 'negociation',
  phase: 'avant',
  essentiel: {
    idee: ['Avant de négocier, écrivez votre but et votre seuil.', 'Un but ambitieux rapporte plus. Le seuil vous protège.'],
    gestes,
  },
  illustration: {
    id: 'trois-reperes',
    src: 'art/trois-reperes.svg',
    alt: 'Une feuille de préparation à trois lignes, pour un cas fictif de salaire. Mon but : 48 000 euros par an. Mon seuil : 44 000 euros, en dessous je refuse. Sans accord : je garde mon poste actuel, 42 000 euros, à une heure de chez moi. Une flèche montre que le seuil se place au-dessus de la solution de rechange.',
    legende: 'Cas fictif. But ambitieux : Zetik et Stuhlmacher, 2002. Seuil et solution de rechange : Fisher, Ury et Patton.',
    conclusion: 'Le seuil se place au-dessus de ce que donne la solution de rechange.',
  },
  ouverture: {
    id: 'frise-munich',
    src: 'art/frise-munich.svg',
    alt: 'Frise, Munich, septembre 1972, une prise d’otages, en cinq moments. Le 5 septembre, vers 4 h, huit membres de Septembre noir entrent dans le village olympique. Le même jour, deux membres de l’équipe d’Israël sont tués, neuf sont pris en otages. Les ravisseurs réclament plus de 200 prisonniers, puis un avion, et les échéances reculent. À la base de Fürstenfeldbruck, les neuf otages sont tués, avec un policier et cinq ravisseurs. En 2022, le président allemand demande pardon, et une commission d’historiens est annoncée. Sous chaque moment, ce que les historiens relèvent. Avant : ni plan de crise, ni négociateur formé. Ceux qui comptent : la police relevait de la Bavière, l’armée ne pouvait pas intervenir. Pendant : les mêmes responsables parlent et décident. Conclure : un départ promis, une ruse sans les moyens de la mener. Après : des questions restées trop longtemps sans réponse. En bas : en mémoire des onze membres de l’équipe olympique d’Israël, et du policier tué. Un cas historique illustre : il ne prouve pas.',
    legende: 'Oberloskamp, Riegler, 2022. Agence fédérale d’éducation civique, 2022. Gouvernement fédéral allemand, 2022. Wolff, 2002.',
    conclusion: 'Chaque fiche du cycle reprend une de ces étapes, avec Cuba 1962 en regard.',
  },
  histoire: {
    munich: 'Avant la crise : ni plan, ni unité spéciale, ni négociateur formé.',
    cuba: 'Un but redit jusqu’au bout : les bases de missiles doivent partir.',
    sources: ['oberloskamp-2022', 'frus-1962-d96'],
  },
  video: {
    id: 'salaire-yael',
    src: 'videos/salaire-yael.mp4',
    poster: 'videos/salaire-yael.jpg',
    portrait: { src: 'videos/salaire-yael-portrait.mp4', poster: 'videos/salaire-yael-portrait.jpg' },
    title: 'Le salaire de Yaël, préparé en trois lignes',
    // Repères recalés sur tools/art/videos/salaire_yael.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 3.5,
        label: 'Avant',
        title: 'Avant : arriver sans rien écrire',
        lines: [
          'Yaël n’a rien écrit. La fondatrice propose 43 000 euros. Yaël accepte.',
          'Un mois plus tard, un collègue au même poste lui dit qu’il gagne 47 000 euros. Elle se sent piégée.',
        ],
      },
      {
        t: 13.5,
        label: 'Le but',
        title: 'Étape 1 : écrire un but ambitieux',
        lines: ['La veille, Yaël écrit son but : 48 000 euros.'],
      },
      {
        t: 21.5,
        label: 'Le seuil',
        title: 'Étape 2 : écrire son seuil et son plan sans accord',
        lines: ['Son seuil : 44 000 euros, le plus bas qu’elle accepte. Sans accord, elle garde son poste, à 42 000 euros.'],
      },
      {
        t: 30.5,
        label: 'Viser',
        title: 'Étape 3 : pendant, garder le but en tête',
        lines: [
          'La fondatrice propose 43 000 euros.',
          'Yaël : « C’est sous ce que je peux accepter. Je vise 48 000 euros, voici pourquoi. » La fondatrice propose 46 000 euros.',
        ],
      },
      {
        t: 40.5,
        label: 'Relire',
        title: 'Étape 4 : après, relire son seuil',
        lines: ['Yaël est d’abord déçue. Puis elle relit sa feuille : l’accord est 2 000 euros au-dessus de son seuil.'],
      },
      {
        t: 49,
        label: 'Après',
        title: 'Après : signer, satisfaite',
        lines: [
          'Elle signe, satisfaite.',
          'Un but ambitieux, écrit : des méta-analyses, niveau A. Garder le but en tête : des expériences, niveau B.',
          'Relire le seuil après : une expérience, niveau C.',
          'Le seuil et le plan sans accord : avis de praticiens, niveau D.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'Avant une négociation qui compte : un salaire, un planning, un prix.',
    etapes: [
      'Écrire son but : ambitieux, et défendable.',
      'Écrire son [[seuil]] : en dessous, c’est non.',
      'Écrire le besoin qui se cache derrière sa demande.',
    ],
    bilan: 'Le résultat dépasse-t-il votre seuil ? Approche-t-il votre but ?',
  },
  lecture: [
    {
      id: 'feuille',
      titre: 'Trois lignes sur une feuille',
      resume: 'Mon but, mon seuil, et ce que je fais sans accord.',
      lines: [
        '**Mon but**',
        'Le meilleur résultat réaliste.',
        'Ambitieux, mais défendable devant l’autre.',
        '**Mon seuil**',
        'Le résultat le plus bas que vous acceptez.',
        'En dessous, vous refusez.',
        '**Sans accord**',
        'Ce que vous ferez sans accord.',
        'Un autre poste, un autre partenaire, un autre financeur.',
        'Votre seuil se place au-dessus de ce que donne cette solution.',
        '**Un exemple fictif**',
        'Yaël négocie son salaire dans une jeune entreprise.',
        'But : 48 000 euros par an. Seuil : 44 000 euros.',
        'Sans accord, elle garde son poste actuel, à 42 000 euros.',
        'Ce poste est à une heure de chez elle.',
        'Le plan sans accord vient de [[praticien|praticiens]], Fisher, Ury et Patton.',
        'Eux se méfient d’un seuil fixé d’avance et trop rigide.',
        'Ils parlent plutôt d’un signal d’alarme : en dessous, prendre le temps de réfléchir avant d’accepter.',
      ],
      sources: ['fisher-ury-patton-2011'],
    },
    {
      id: 'viser-haut',
      titre: 'Viser haut : ce que montrent les études',
      resume: 'Un but ambitieux augmente votre part. La part commune reste la même.',
      lines: [
        'Une [[meta-analyse]] de 2002 réunit 22 rapports de recherche.',
        'Les négociateurs qui ont un but précis et difficile obtiennent plus qu’avec un but facile ou flou.',
        'Une méta-analyse plus récente réunit 32 études.',
        'Elle confirme l’effet d’un but ambitieux sur votre part.',
        'Elle ne trouve pas d’effet d’un but précis.',
        'Elle ne trouve pas d’effet sur ce que les deux obtiennent ensemble.',
        'Cette seconde méta-analyse n’est pas encore relue par d’autres chercheurs.',
        'Les participants sont surtout des étudiants.',
        'Agrandir la part commune : voir la fiche sur ce qui peut s’échanger.',
      ],
      sources: ['zetik-stuhlmacher-2002', 'hossiep-2020'],
    },
    {
      id: 'satisfaction',
      titre: 'Obtenir plus, et en être content',
      resume: 'Penser au but pendant, relire le seuil après.',
      vitesse: 'complet',
      lines: [
        'Trois expériences d’une même équipe, en négociation simulée.',
        'Les personnes centrées sur leur but obtiennent plus.',
        'Les personnes centrées sur leur seuil obtiennent moins.',
        'Pourtant, les premières sont moins satisfaites de leur accord.',
        'Dans la troisième expérience, les chercheurs rappellent ensuite leur seuil.',
        'Leur satisfaction remonte.',
        'En pratique : pendant, pensez au but.',
        'Après, relisez votre seuil avant de juger l’accord.',
      ],
      sources: ['galinsky-mussweiler-medvec-2002'],
    },
    {
      id: 'besoin',
      titre: 'Ma demande et mon besoin',
      resume: 'La demande est une solution. Le besoin dit pourquoi.',
      lines: [
        'Une demande est une solution précise.',
        'Le 1er janvier, 48 000 euros, un poste d’ingénieur.',
        'Le besoin dit pourquoi vous la voulez.',
        'Du repos après une série de nuits. Un salaire qui couvre le loyer. Un outil prêt à temps.',
        'Un même besoin accepte souvent plusieurs solutions.',
        'Dire le besoin laisse l’autre en proposer.',
        'Cette distinction vient de praticiens. Elle n’a pas été mesurée seule.',
      ],
      sources: ['fisher-ury-patton-2011'],
    },
    {
      id: 'mon-etat',
      titre: 'Arriver prêt à réfléchir',
      resume: 'Trop agité ou éteint, d’abord revenir au milieu.',
      lines: [
        'Juste avant la rencontre, repérez votre état.',
        'Trop agité : le cœur bat vite, les phrases se préparent toutes seules.',
        'Éteint : envie d’en finir, de dire oui à tout.',
        'Dans les deux cas, revenez d’abord au milieu.',
        'Les gestes sont dans la fiche « Le stress ».',
      ],
      sources: ['nordanger-braarud-2014'],
    },
  ],
  exemples: [
    {
      id: 'salaire',
      contexte: 'startup',
      titre: 'Le salaire de Yaël',
      situation: [
        'Yaël reçoit une offre d’une jeune entreprise.',
        'Elle gagne aujourd’hui 42 000 euros par an.',
        'Son poste actuel est à une heure de chez elle.',
        'L’entretien sur le salaire a lieu demain.',
      ],
      maladroit: {
        lines: [
          'Yaël n’écrit rien.',
          'La fondatrice propose 43 000 euros.',
          'Yaël pense : « C’est plus que maintenant. » Elle accepte.',
        ],
        suite: ['Un mois plus tard, elle parle avec un collègue au même poste.', 'Il gagne 47 000 euros. Elle se sent piégée.'],
      },
      reussi: {
        lines: [
          'La veille, Yaël écrit trois lignes.',
          'But : 48 000 euros. Seuil : 44 000 euros. Sans accord : elle garde son poste.',
          'La fondatrice propose 43 000 euros.',
          'Yaël : « C’est sous ce que je peux accepter. Je vise 48 000 euros, voici pourquoi. »',
          'Elles concluent à 46 000 euros.',
          'Yaël est d’abord déçue. Puis elle relit sa feuille : 2 000 euros au-dessus de son seuil.',
        ],
        suite: ['Elle signe, satisfaite.', 'Elle commence sans rancœur.'],
      },
      debrief: [
        'Sans seuil écrit, le premier chiffre est devenu le repère.',
        'Le but écrit a tiré le résultat vers le haut.',
        'Relire le seuil a changé la façon de juger l’accord.',
      ],
    },
    {
      id: 'planning',
      contexte: 'equipe-soignante',
      titre: 'Le planning des fêtes',
      situation: [
        'Dans un service, chacun dépose ses souhaits pour le planning des fêtes.',
        'Sacha, infirmier, veut le 1er janvier.',
        'Trois collègues le demandent aussi.',
      ],
      maladroit: {
        lines: ['Sacha : « Je veux le 1er janvier. Je l’ai déjà travaillé l’an dernier. »', 'La cadre : « Vous êtes quatre à le demander. »'],
        suite: ['Le ton monte.', 'La cadre tire au sort. Sacha perd, et garde de la rancœur.'],
      },
      reussi: {
        lines: [
          'Avant la réunion, Sacha sépare sa demande de son besoin.',
          'Demande : le 1er janvier. Besoin : une soirée avec sa fille pendant les fêtes.',
          'Sacha : « Ce qui compte pour moi, c’est une soirée avec ma fille pendant les fêtes. »',
          '« Le 31 au soir me va aussi. »',
          'Une collègue préfère justement travailler le 31.',
        ],
        suite: ['Sacha a son 31 au soir.', 'Le 1er janvier se répartit entre les trois autres.'],
      },
      debrief: [
        'La demande seule mettait quatre personnes en concurrence pour un seul jour.',
        'Le besoin a ouvert une autre solution.',
        'Le préparer avant la réunion a évité de le chercher sous tension.',
      ],
    },
    {
      id: 'partage',
      contexte: 'recherche',
      titre: 'Le partage d’un financement',
      situation: [
        'Kim prépare une demande de financement avec un laboratoire partenaire.',
        'Il faut décider de la part du budget de chaque équipe.',
        'Le partenaire a plus de renommée.',
      ],
      maladroit: {
        lines: [
          'Kim arrive sans chiffre, un peu intimidé.',
          'Le partenaire propose 25 % pour l’équipe de Kim.',
          'Kim accepte, soulagé que la discussion soit finie.',
        ],
        suite: ['Avec 25 %, Kim ne peut pas payer le doctorant prévu.', 'Son équipe porte la moitié du travail.'],
      },
      reussi: {
        lines: [
          'Avant, Kim note son état : tendu. Il marche dix minutes.',
          'Il écrit : but 45 %, seuil 35 %, le coût du doctorant.',
          'Sans accord : déposer seul à un autre appel, en juin.',
          'Le partenaire propose 25 %.',
          'Kim : « Avec 25 %, le doctorant n’est pas financé. Il porte la moitié du travail. »',
          'Ils concluent à 40 %.',
        ],
        suite: ['Le doctorant est financé.', 'Le partenariat reste cordial.'],
      },
      debrief: [
        'L’intimidation a poussé à finir vite.',
        'Le seuil venait du coût réel du doctorant.',
        'Il a donné une raison de refuser 25 %.',
        'La solution de rechange existait : la connaître a rendu le refus possible.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'La veille',
        faire: ['Écrire votre but, votre seuil, et ce que vous ferez sans accord.', 'Séparer votre demande de votre besoin.'],
        eviter: ['Compter sur votre intuition le jour même.', 'Fixer un seuil plus bas que votre solution de rechange.'],
      },
      {
        situation: 'Juste avant',
        faire: ['Repérer votre état.', 'Redescendre ou vous relancer si besoin.'],
        eviter: ['Entrer encore agité par la réunion précédente.', 'Entrer pressé d’en finir.'],
      },
      {
        situation: 'Pendant',
        faire: ['Garder votre but en tête.', 'Dire votre besoin quand la demande bloque.'],
        eviter: ['Prendre le premier chiffre de l’autre comme repère.', 'Changer de seuil sous la pression.'],
      },
      {
        situation: 'Après',
        faire: ['Comparer l’accord à votre seuil, puis à votre but.'],
        eviter: ['Juger l’accord sur votre seul but.'],
      },
    ],
  },
  diapos,
};
