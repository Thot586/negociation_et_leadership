import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 11, négocier, pendant : tenir sous pression.
 *
 * Sources ouvertes le 18 décembre 2026 (résumés) : De Dreu (2003), 2 études ; Hüffmeier et coll. (2014),
 * méta-analyse de 34 études ; Shaw, Wild et Colquitt (2003), méta-analyse de 54 échantillons (PubMed).
 * Brooks et Schweitzer (2011) et Gollwitzer et Sheeran (2006) : déjà vérifiées pour le socle.
 * Nelson (2009), document de formation en négociation de crise : séparer les rôles, avis de praticiens.
 */

const gestes: Geste[] = [
  {
    id: 'ralentir',
    texte:
      'Quand le temps presse, ralentir la décision importante. « Je vous réponds demain à 10 h. » Sous la pression du temps, les personnes raisonnent avec des raccourcis. Elles concluent des accords moins bons pour les deux.',
    court: 'Pressé : « Je réponds demain, 10 h. »',
    preuve: 'B',
    sources: ['de-dreu-2003', 'combalbert-mery-2019'],
  },
  {
    id: 'pas-pour-calmer',
    texte:
      'Ne pas céder pour faire baisser la tension. Chaque concession se fait contre quelque chose. L’anxiété pousse à demander moins et à partir plus tôt.',
    court: 'Ne pas céder pour calmer la tension.',
    preuve: 'B',
    sources: ['brooks-schweitzer-2011', 'combalbert-mery-2019'],
  },
  {
    id: 'roles',
    texte:
      'À plusieurs, séparer les rôles : une personne parle, une autre décide. Celle qui parle peut dire : « Je dois en parler avant de m’engager. »',
    court: 'Celle qui parle ne décide pas seule.',
    preuve: 'D',
    sources: ['nelson-2009', 'combalbert-mery-2019'],
  },
  {
    id: 'expliquer',
    texte:
      'Annoncer une décision difficile avec sa raison. Une explication rend la décision plus juste aux yeux de l’autre. C’est particulièrement vrai si la décision lui déplaît.',
    court: 'Une décision difficile, avec sa raison.',
    preuve: 'A',
    sources: ['shaw-2003'],
  },
  {
    id: 'feuille',
    texte:
      'Garder votre feuille de préparation visible. Elle rappelle votre objectif, votre seuil et votre plan sans accord. Un plan prévu d’avance aide à passer à l’acte. La feuille sous les yeux n’a pas été testée.',
    court: 'Ma feuille sous les yeux.',
    preuve: 'C',
    sources: ['gollwitzer-sheeran-2006'],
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
    titre: 'Tenir sous pression',
    puces: ['Négocier, pendant la rencontre.'],
    notes:
      'Le temps presse, l’autre insiste, la tension monte. Dans ces moments, la réflexion se rétrécit. Quelques gestes simples protègent l’accord.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Sous pression, la pensée se rétrécit',
    puces: ['Pressé, je raisonne avec des raccourcis.', 'Ralentir et répartir les rôles protège l’accord.'],
    etapes: 2,
    notes:
      'Deux études montrent que la pression du temps pousse à conclure vite. Les personnes s’appuient plus sur des clichés au sujet de l’autre. Elles trouvent moins d’accords bons pour les deux. La parade est simple : ralentir, et ne pas tout porter seul.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Pendant la rencontre',
    puces: [puce('ralentir'), puce('pas-pour-calmer'), puce('roles'), puce('expliquer')],
    etapes: 4,
    notes:
      'Premier geste : ralentir la décision importante, avec une heure de réponse. Deuxième : ne pas céder pour faire baisser la tension. Quatre expériences étudient l’anxiété en négociation. Les personnes anxieuses demandent moins et partent plus tôt. Troisième : séparer celle qui parle de celle qui décide. C’est une pratique des équipes de crise. Quatrième : annoncer une décision difficile avec sa raison. Une méta-analyse porte sur 54 échantillons. Avec une explication, la décision paraît plus juste à l’autre.',
  },
  {
    id: 'roles-schema',
    gabarit: 'schema',
    titre: 'Une personne parle, une autre décide',
    media: { type: 'illustration', ref: 'qui-parle-qui-decide' },
    notes:
      'Cas fictif. Un patient exige de sortir tout de suite. L’interne lui parle, au calme. La psychiatre de garde décide, hors de la pièce. L’interne peut dire : « Je dois en parler avant de vous répondre. » La pression ne pèse plus sur une seule personne.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour un accord important',
    puces: [puce('feuille'), 'Vérifier l’échéance réelle : « Pour quelle heure exactement ? »'],
    etapes: 2,
    notes:
      'Garder votre préparation sous les yeux. Un plan écrit à l’avance aide à agir comme prévu. Vérifier l’échéance réelle. La pression fait souvent sous-estimer le temps disponible. C’est un conseil de praticiens.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'Le client pressé',
    puces: [
      'Client : « Signez ce soir, sinon je vais ailleurs. »',
      'Signer dans l’urgence : une clause coûteuse passe.',
      '« Je vous réponds demain à 10 h. »',
      'Le lendemain : la pénalité est plafonnée.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Un client exige une signature le soir même. Première version : Sam signe dans l’urgence, et une clause de pénalité passe. Seconde version : Sam promet une réponse le lendemain à 10 h. La nuit permet de relire. Le lendemain, Sam propose de plafonner la pénalité. Le client accepte, et signe à midi.',
  },
  {
    id: 'video-client',
    gabarit: 'video',
    titre: 'Le client pressé, pas à pas',
    media: { type: 'video', ref: 'client-presse' },
    notes:
      'La vidéo dure moins de deux minutes, sans son. Sam signe dans l’urgence. Trois mois après, la pénalité de retard coûte cher. Annoncer une heure de réponse précise, puis relire sa préparation. Relire le contrat à 2. Répondre à l’heure promise en expliquant sa décision. Le client accepte une pénalité plafonnée. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Une heure de réponse, pour ralentir.',
      'Une personne parle, une autre décide.',
      'Expliquer la décision difficile.',
      'Décider dans l’urgence fixée par l’autre.',
      'Céder pour calmer la tension.',
      'Créer moi-même une fausse urgence.',
    ],
    notes:
      'À faire : donner une heure de réponse pour ralentir. Séparer la personne qui parle de celle qui décide. Expliquer une décision difficile. À éviter : décider dans l’urgence fixée par l’autre. Céder pour calmer la tension. Créer soi-même une fausse urgence : c’est une manipulation.',
  },
];

export const ficheSousPression: Fiche = {
  id: 'tenir-sous-pression',
  titre: 'Tenir sous pression',
  court: 'Sous pression',
  volet: 'negociation',
  phase: 'pendant',
  essentiel: {
    idee: ['Sous pression, la pensée se rétrécit et les concessions viennent vite.', 'Ralentir et répartir les rôles protège l’accord.'],
    gestes,
  },
  illustration: {
    id: 'qui-parle-qui-decide',
    src: 'art/qui-parle-qui-decide.svg',
    alt: 'Cas fictif aux urgences. Dans une pièce, un patient exige de sortir tout de suite. L’interne explique « Je dois en parler avant de vous répondre. » Hors de la pièce, la psychiatre de garde décide. Une flèche va de l’une à l’autre. La pression ne pèse plus sur une seule personne.',
    legende: 'Cas fictif. Nelson décrit en 2009 une pratique des équipes de négociation de crise. Avis de praticiens.',
    conclusion: 'Celle qui parle ne décide pas seule.',
  },
  histoire: {
    munich: 'Les mêmes responsables parlent au chef du [[commando]] et décident. Certains s’offrent comme otages.',
    cuba: 'Robert Kennedy demande un engagement pour le lendemain. Il écrit que ce n’est pas un ultimatum.',
    sources: ['wolff-2002', 'frus-1962-d96'],
  },
  video: {
    id: 'client-presse',
    src: 'videos/client-presse.mp4',
    poster: 'videos/client-presse.jpg',
    portrait: { src: 'videos/client-presse-portrait.mp4', poster: 'videos/client-presse-portrait.jpg' },
    title: 'Le client pressé : tenir sous pression',
    // Repères recalés sur tools/art/videos/client_presse.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 6,
        label: 'Avant',
        title: 'Avant : signer dans l’urgence',
        lines: [
          'Lundi, 18 h. Le client écrit : « Signez ce soir, sinon je vais ailleurs. »',
          'Sous pression, Sam signe à 22 h. La pénalité de retard échappe à sa relecture.',
          'Trois mois après, 2 jours de retard coûtent 20 000 euros.',
        ],
      },
      {
        t: 32.2,
        label: 'Une heure',
        title: 'Étape 1 : donner une heure précise',
        lines: [
          'Sam répond : « Je tiens à ce contrat. Je vous réponds demain à 10 h. »',
          'Sous la pression du temps, les accords sont moins bons.',
        ],
      },
      {
        t: 46.9,
        label: 'Sa feuille',
        title: 'Étape 2 : relire sa feuille',
        lines: [
          'Sam relit sa préparation. Son objectif, son seuil et son plan sans accord y figurent.',
          'Deux autres clients sont en vue. Sam n’a pas besoin de céder pour calmer la tension.',
        ],
      },
      {
        t: 61,
        label: 'À deux',
        title: 'Étape 3 : relire à deux',
        lines: [
          'Le soir, Sam relit le contrat avec son associée.',
          'L’associée : « Cette pénalité n’a pas de plafond. » Sam : « Je la discute demain. »',
        ],
      },
      {
        t: 78.7,
        label: 'Sa raison',
        title: 'Étape 4 : répondre, avec sa raison',
        lines: [
          'Mardi, 10 h, comme promis : « Tout me convient, sauf la pénalité. Je propose un plafond : un retard ne doit pas couler l’entreprise. »',
        ],
      },
      {
        t: 94.4,
        label: 'Après',
        title: 'Après : signé, avec un plafond',
        lines: [
          'Le client accepte une pénalité plafonnée. Il signe à midi.',
          'Fixer une heure précise. La pression du temps dégrade les accords. Niveau B. Ne pas céder pour calmer : l’anxiété fait demander moins, niveau B.',
          'Une décision avec sa raison : une méta-analyse, niveau A. Relire à deux : avis de praticiens, niveau D.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'La prochaine fois qu’une personne vous presse de répondre tout de suite.',
    etapes: [
      'Répondre : « Je vous réponds demain, à 10 h. »',
      'Relire sa feuille : but, seuil, [[solution-de-rechange|plan sans accord]].',
      'Répondre à l’heure dite, avec sa raison.',
    ],
    bilan: 'Auriez-vous cédé en répondant tout de suite ?',
  },
  lecture: [
    {
      id: 'temps',
      titre: 'Le temps qui presse',
      resume: 'Pressé, chacun raisonne avec des raccourcis.',
      lines: [
        'Deux études ont mis des négociateurs sous pression du temps.',
        'Pressés, ils veulent conclure vite.',
        'Ils s’appuient plus sur des clichés au sujet de l’autre.',
        'Ils corrigent moins l’idée que l’autre veut l’inverse.',
        'Ils concluent des accords moins bons pour les deux.',
        '**En pratique**',
        'Pour une décision importante, donner une heure de réponse.',
        '« Je vous réponds demain à 10 h. » « Laissez-moi jusqu’à la fin de la réunion. »',
        'Ne jamais créer soi-même une fausse urgence : c’est une manipulation.',
        'En soin, l’urgence est parfois réelle. Les protocoles guident alors les gestes.',
      ],
      sources: ['de-dreu-2003'],
    },
    {
      id: 'anxiete',
      titre: 'L’anxiété fait céder',
      resume: 'Demander moins, partir tôt.',
      lines: [
        'Quatre expériences ont rendu des étudiants anxieux.',
        'Ils s’attendent à obtenir moins.',
        'Ils demandent moins au départ, ou quittent la négociation plus tôt.',
        'Dans la seule expérience qui l’a mesuré, ils gagnent moins.',
        'Céder pour faire baisser la tension soulage un moment.',
        'Mais l’accord reste, avec ce qu’il coûte.',
        'Les gestes pour redescendre sont dans la fiche « Le stress ».',
      ],
      sources: ['brooks-schweitzer-2011'],
    },
    {
      id: 'dur-doux',
      titre: 'Dur ou doux ?',
      resume: 'Dur rapporte plus d’argent, doux garde la relation.',
      lines: [
        'Une [[meta-analyse]] réunit 34 études sur un type de négociation. Chaque gain pour l’un représente une perte pour l’autre.',
        'Une stratégie dure rapporte plus, en argent.',
        'Une stratégie douce donne de meilleurs liens et un meilleur ressenti.',
        'La douceur ne l’emporte pas, même quand une rupture coûte cher.',
        'Dans une relation durable, rester ferme sur l’objectif et courtois dans l’échange. C’est un avis de [[praticien|praticiens]].',
      ],
      sources: ['hueffmeier-2014'],
    },
    {
      id: 'roles',
      titre: 'À plusieurs : qui parle, qui décide',
      resume: 'Une pratique des équipes de crise.',
      lines: [
        'Les équipes de négociation de crise séparent les rôles.',
        'Une personne parle. Une autre décide.',
        'Celle qui parle garde la vue sur l’autre, sans porter la décision.',
        'Consulter quelqu’un donne du temps. « Je dois en parler avant de m’engager. »',
        'La pression ne pèse plus sur une seule personne.',
        'Dans un service de soins, l’interne peut parler et le senior décider.',
        'Combalbert et Mery appliquent cette répartition en entreprise. Le négociateur reste au contact et le décideur à distance.',
        'Ces pratiques viennent de praticiens. Elles n’ont pas été mesurées en négociation ordinaire.',
      ],
      sources: ['nelson-2009', 'combalbert-mery-2019'],
    },
    {
      id: 'expliquer',
      titre: 'Annoncer une décision avec sa raison',
      resume: 'Une méta-analyse de 54 échantillons.',
      lines: [
        'Un adage dit qu’il ne faut jamais se justifier.',
        'Les études disent l’inverse pour une décision difficile.',
        'Une méta-analyse réunit 54 échantillons.',
        'Une explication rend la décision plus juste aux yeux de l’autre.',
        'Elle améliore aussi sa réaction : plus de coopération, moins de représailles.',
        'L’effet est plus fort quand la décision est défavorable à l’autre.',
        'Il augmente aussi quand une contrainte extérieure explique la décision. Un simple choix personnel a moins d’effet.',
        '« Je ne peux pas, le budget est gelé jusqu’en septembre. »',
        'La raison doit être vraie. Une fausse raison est un mensonge.',
        'S’excuser d’un tort est autre chose : voir la fiche « Débriefer et réparer ».',
      ],
      sources: ['shaw-2003'],
    },
  ],
  exemples: [
    {
      id: 'sortie',
      contexte: 'patients',
      titre: 'Un patient qui exige de sortir',
      situation: [
        'Aux urgences, un patient hospitalisé depuis hier exige de sortir immédiatement.',
        'Il crie, et menace de porter plainte.',
        'L’interne est seule dans la pièce avec lui.',
      ],
      maladroit: {
        lines: ['L’interne veut faire baisser la tension.', 'Elle dit : « D’accord, vous pourrez sortir ce soir. »'],
        suite: ['La psychiatre de garde n’est pas d’accord.', 'Le patient se sent trahi, et la crise reprend plus fort.'],
      },
      reussi: {
        lines: [
          'L’interne : « Je vous entends : vous voulez sortir, et vous êtes en colère. »',
          '« Qu’est-ce qui vous presse de sortir ? »',
          'Le patient : « Mon chat est seul chez moi depuis hier. »',
          '« La décision ne dépend pas que de moi. J’en parle à la psychiatre de garde. Je reviens dans vingt minutes. »',
          'La psychiatre écoute, explique sa décision et rappelle au patient ses droits.',
          'Une voisine accepte de nourrir le chat.',
        ],
        suite: ['Le patient accepte de rester jusqu’au lendemain matin.', 'Il sort avec un rendez-vous, sans nouvelle crise.'],
      },
      debrief: [
        'Céder pour calmer a créé une promesse impossible à tenir.',
        'Demander ce qui le pressait a fait apparaître un besoin concret.',
        'Distinguer les rôles de discussion et de décision a soulagé l’interne.',
        'Une heure de retour précise a aidé le patient à attendre.',
      ],
    },
    {
      id: 'client',
      contexte: 'startup',
      titre: 'Le client pressé',
      situation: [
        'Sam négocie un contrat avec un gros client.',
        'Le client écrit à 18 h. « Signez ce soir, sinon je vais ailleurs. »',
        'Le contrat contient une pénalité de retard très lourde.',
      ],
      maladroit: {
        lines: ['Sam a peur de perdre le client.', 'Sam signe à 22 h, sans relire la pénalité.'],
        suite: ['Trois mois après, 2 jours de retard coûtent 20 000 euros.'],
      },
      reussi: {
        lines: [
          'Sam répond : « Je tiens à ce contrat. Je vous donne ma réponse demain à 10 h. »',
          'Le soir, Sam relit avec son associée.',
          'Le lendemain : « Tout me convient, sauf la pénalité. Voici ce que je propose. »',
        ],
        suite: ['Le client accepte une pénalité plafonnée.', 'Il signe à midi.'],
      },
      debrief: [
        'L’urgence venait du client, la décision restait à Sam.',
        'Une heure de réponse précise a montré du sérieux, pas de l’hésitation.',
        'Relire à deux a repéré la clause coûteuse.',
      ],
    },
    {
      id: 'diner',
      contexte: 'famille',
      titre: 'La dispute avant le dîner',
      situation: [
        'Il est 19 h. Jo rentre épuisé.',
        'Son conjoint veut décider des vacances immédiatement. Les réservations ferment ce soir.',
        'Le ton monte.',
      ],
      maladroit: {
        lines: ['Jo : « Fais comme tu veux ! »', 'La réservation est faite, sans Jo.'],
        suite: ['Pendant les vacances, Jo fait la tête.', 'La dispute revient.'],
      },
      reussi: {
        lines: [
          'Jo : « Je suis trop fatigué pour bien choisir. »',
          '« La réservation ferme à quelle heure ? »',
          'Le conjoint : « Minuit. »',
          'Jo : « Mangeons, puis décidons à 21 h. »',
        ],
        suite: ['À 21 h, ils choisissent ensemble en dix minutes.', 'Les vacances se passent bien.'],
      },
      debrief: [
        'La fatigue et l’urgence ont poussé Jo à céder pour en finir.',
        'Vérifier l’échéance réelle a montré qu’il restait du temps.',
        'Une heure précise a calmé les deux.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Quand le temps presse',
        faire: ['Vérifier l’échéance réelle.', 'Donner une heure de réponse précise.'],
        eviter: ['Décider dans l’urgence fixée par l’autre.', 'Créer vous-même une fausse urgence.'],
      },
      {
        situation: 'Quand la tension monte',
        faire: ['Redescendre avant de répondre.', 'Garder votre feuille sous les yeux.'],
        eviter: ['Céder pour calmer la tension.', 'Promettre ce que vous ne pouvez pas tenir.'],
      },
      {
        situation: 'À plusieurs',
        faire: ['Séparer celle qui parle de celle qui décide.'],
        eviter: ['Tout porter seul.'],
      },
      {
        situation: 'Pour annoncer un refus',
        faire: ['Donner la raison de la décision.'],
        eviter: ['Annoncer sans explication.'],
      },
    ],
  },
  diapos,
};
