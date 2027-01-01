import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 18, diriger : équipe de soins, briefings, alerte, crise.
 *
 * Résumés PubMed lus le 18 décembre 2026 : Hughes et coll. (2016) ; Neily et coll. (2010) ; Müller et coll. (2018) ;
 * Okuyama, Wagner et Bijnen (2014) ; Hunziker et coll. (2011). Guide SAED de la HAS (2014), lu pendant la recherche.
 * SBAR et SAED ont été pensés pour des situations somatiques urgentes : en psychiatrie, c'est une extension, dite sur la page.
 * Aucune promesse sur la mortalité : l’étude citée n’a pas tiré au sort.
 * Relecture scientifique du 25 décembre 2026 : qualité des études SAED, limite du débriefing, sécurité en crise.
 */

const gestes: Geste[] = [
  {
    id: 'briefing',
    texte:
      'Avant la garde ou l’intervention, prévoir un court [[briefing]]. Qui fait quoi ? Quels risques anticiper ? Qui appeler ? Les formations au travail d’équipe en santé améliorent les pratiques. Le briefing seul n’a pas été testé.',
    court: 'Un court briefing : qui fait quoi, quels risques.',
    preuve: 'C',
    sources: ['hughes-2016', 'neily-2010'],
  },
  {
    id: 'saed',
    texte:
      'Pour un appel urgent, préparer 4 phrases. Présenter la situation, les antécédents, votre évaluation et votre demande. C’est la méthode [[saed|SAED]]. La plupart des études sont de faible qualité. La preuve reste au mieux modérée. Elle porte surtout sur les appels d’infirmier à médecin.',
    court: 'Un appel en quatre phrases : la méthode SAED.',
    preuve: 'B',
    sources: ['muller-2018', 'has-saed-2014'],
  },
  {
    id: 'inquiet',
    texte:
      'Une règle d’équipe : chacun peut dire « Je suis inquiet pour ce patient. » La réponse attendue : « Merci. Dis-m’en plus. » Hésiter à parler contribue aux erreurs de communication.',
    court: '« Je suis inquiet. » « Merci, dis-m’en plus. »',
    preuve: 'C',
    sources: ['okuyama-2014'],
  },
  {
    id: 'crise',
    texte:
      'En crise, une seule personne dirige. Elle annonce la situation, la priorité et les rôles de chacun. C’est un avis de praticiens. En réanimation, un mauvais leadership accompagne souvent des défauts de soins.',
    court: 'En crise : une personne dirige, à voix haute.',
    preuve: 'D',
    sources: ['hunziker-2011'],
  },
  {
    id: 'debrief',
    texte:
      'Après l’événement, débriefer brièvement le travail. Qu’est-ce qui a marché ? Que changer ? Le gain atteint environ 20 à 25 % en médecine comme ailleurs. Après un choc traumatisant, le débriefing psychologique n’est pas conseillé.',
    court: 'Après : ce qui a marché, ce qui change.',
    preuve: 'A',
    sources: ['tannenbaum-2013', 'rose-2002'],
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
    titre: 'Équipe de soins : briefings, alerte, crise',
    puces: ['Diriger.'],
    notes:
      'Dans une équipe de soins, beaucoup d’erreurs viennent d’une information mal passée. Des gestes courts, répétés à chaque garde, aident à la faire passer.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Des gestes courts, à chaque garde',
    puces: ['Une information mal passée crée des erreurs.', 'Briefing, appel en quatre phrases, droit d’alerter.'],
    etapes: 2,
    notes:
      'Une méta-analyse étudie la formation au travail d’équipe en santé. Elle relève des progrès dans les avis des participants et l’apprentissage. Les pratiques et les résultats progressent aussi. Ces formations enseignent des gestes simples, répétés.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Avant, pendant, en crise',
    puces: [puce('briefing'), puce('saed'), puce('inquiet'), puce('crise')],
    etapes: 4,
    notes:
      'Premier geste : un court briefing avant la garde. Deuxième : un appel urgent en quatre phrases, la méthode SAED. Troisième : une règle d’équipe, chacun peut dire « je suis inquiet ». Quatrième : en crise, une seule personne dirige, à voix haute. Les 2 derniers gestes reposent sur des synthèses et des avis professionnels. Les chercheurs ne les ont pas testés séparément.',
  },
  {
    id: 'appel',
    gabarit: 'schema',
    titre: 'Un appel de nuit, en quatre phrases',
    media: { type: 'illustration', ref: 'appel-saed' },
    notes:
      'Cas fictif. Malo, infirmier de nuit, appelle Rose, interne de garde. Sans ordre clair, Rose pose 10 questions. Elle arrive 1 heure après. En quatre phrases, elle sait tout de suite quoi faire. Une revue de 11 études examine 26 critères pour les patients. Huit s’améliorent nettement. Onze semblent progresser sans vérification statistique. Six restent stables. Un se dégrade. Les études sont très différentes. La plupart des études sont de faible qualité. La preuve est modérée au mieux.',
  },  {
    id: 'video-appel',
    gabarit: 'video',
    titre: 'Un appel en quatre phrases, pas à pas',
    media: { type: 'video', ref: 'appel-de-nuit' },
    notes:
      'La vidéo dure moins d’une minute, sans son. À 23 h, Malo, infirmier de nuit, appelle Rose, interne de garde. Sans ordre, Rose doit poser beaucoup de questions. Malo présente la situation, les antécédents et son évaluation. Sa quatrième phrase précise sa demande et le délai. Une carte se coche à chaque phrase, et Rose note. Rose arrive en quinze minutes. La preuve est modérée, surtout pour les appels d’infirmier à médecin. En psychiatrie, c’est une extension. Cas fictif.',
  },

  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour aller plus loin',
    puces: [puce('debrief'), 'Mortalité : une grande étude, sans tirage au sort.'],
    etapes: 2,
    notes:
      'Après l’événement, débriefer brièvement le travail. Qu’est-ce qui a marché ? Que changer ? Le débriefing psychologique est déconseillé après un traumatisme. Ici, l’équipe examine son travail. Et restez prudents sur les promesses. Une étude suit 108 hôpitaux. La mortalité baisse après une formation au travail d’équipe. Le programme combine briefings, débriefings et listes de contrôle. Les hôpitaux étudiés ne sont pas répartis par tirage au sort. D’autres explications restent possibles.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'Le patient agité',
    puces: [
      'Trois soignants parlent en même temps.',
      'Le patient s’agite plus fort.',
      '« Je dirige. Priorité : mettre les autres à l’abri. »',
      'Chacun sait quoi faire. Le patient se calme.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Dans la salle commune, un patient renverse une table et crie. Trois soignants lui parlent en même temps. Son agitation augmente. Cette fois, la cadre annonce qu’elle dirige l’intervention. Elle précise la priorité et répartit les rôles. Une seule personne parle au patient. Il se calme.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Un briefing avant la garde.',
      'Un appel en quatre phrases.',
      '« Merci, dis-m’en plus. »',
      'Appeler sans dire ce que vous demandez.',
      'Plusieurs chefs en même temps.',
      'Ignorer un « je suis inquiet ».',
    ],
    notes:
      'À faire : un briefing avant la garde. Un appel urgent en quatre phrases. Répondre « merci, dis-m’en plus » à une inquiétude. À éviter : appeler sans dire ce que vous demandez. Laisser plusieurs personnes diriger en même temps. Ignorer une inquiétude, même vague.',
  },
];

export const ficheEquipeSoins: Fiche = {
  id: 'equipe-de-soins',
  titre: 'Équipe de soins : briefings, alerte, crise',
  court: 'Équipe de soins',
  volet: 'leadership',
  phase: 'leadership',
  essentiel: {
    idee: ['Beaucoup d’erreurs viennent d’une information mal passée.', 'Des gestes courts, répétés à chaque garde, la font passer.'],
    gestes,
  },
  illustration: {
    id: 'appel-saed',
    src: 'art/appel-saed.svg',
    alt: 'Cas fictif : Malo, infirmier de nuit, appelle Rose, interne de garde. Dans le premier appel, les informations arrivent dans le désordre. « Allô, c’est Malo… Le patient de la 12 ne va pas bien. Il est bizarre. Je ne sais pas trop… » Rose pose dix questions et arrive une heure plus tard. Malo rappelle pour le patient du lit 12. Depuis 22 h, le patient crie qu’il ne supporte plus son traitement. Antécédents, il l’a arrêté il y a trois jours. Évaluation, il n’est pas violent, mais il veut partir. Demande, peux-tu venir dans les vingt minutes ? Rose arrive en quinze minutes. Onze études sur cette méthode évaluent 26 critères pour les patients. Huit s’améliorent nettement. Onze semblent progresser sans vérification statistique. Six restent stables. Un se dégrade. Preuve modérée.',
    legende: 'Cas fictif. Müller et coll., 2018. Haute Autorité de santé, 2014.',
    conclusion: 'Avec 4 phrases ordonnées, l’autre sait immédiatement quoi faire.',
  },
  video: {
    id: 'appel-de-nuit',
    src: 'videos/appel-saed.mp4',
    poster: 'videos/appel-saed.jpg',
    portrait: { src: 'videos/appel-saed-portrait.mp4', poster: 'videos/appel-saed-portrait.jpg' },
    title: 'Un appel en quatre phrases, de nuit',
    // Repères recalés sur tools/art/videos/appel_saed.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 3.5,
        label: 'Avant',
        title: 'Avant : un appel sans ordre',
        lines: [
          'Il est 23 h. Le patient du lit 12 crie et refuse son traitement.',
          'Malo, infirmier de nuit, appelle Rose, interne de garde.',
          'Malo appelle. « Allô, c’est Malo… Le patient de la 12 ne va pas bien. Il est bizarre. »',
          'Rose : « Bizarre comment ? Depuis quand ? Il a pris quoi ? »',
        ],
      },
      {
        t: 12.5,
        label: 'Situation',
        title: 'Étape 1 : la situation',
        lines: ['Ce qui se passe maintenant.', 'Malo : « Le patient du lit 12 crie depuis 22 h. Il dit qu’il ne supporte plus son traitement. »', 'La ligne S de la carte se coche. Rose note.'],
      },
      {
        t: 20.5,
        label: 'Antécédents',
        title: 'Étape 2 : les antécédents',
        lines: ['Ce qu’il faut savoir du patient.', 'Malo : « Il a arrêté son traitement il y a trois jours. »'],
      },
      {
        t: 27.5,
        label: 'Évaluation',
        title: 'Étape 3 : l’évaluation',
        lines: ['Ce que Malo en pense.', 'Malo : « Il n’est pas violent, mais il veut partir. »'],
      },
      {
        t: 34.5,
        label: 'Demande',
        title: 'Étape 4 : la demande',
        lines: ['Ce que Malo attend, et pour quand.', 'Malo : « Peux-tu venir dans les vingt minutes ? »', 'Rose : « J’arrive. Je prends son dossier. »'],
      },
      {
        t: 43.5,
        label: 'Après',
        title: 'Après : Rose arrive',
        lines: [
          'À 23 h 15, Rose arrive au poste avec ses notes.',
          'Une revue de 11 études examine la méthode [[saed|SAED]]. La preuve reste modérée, surtout quand un infirmier appelle un médecin.',
          'Aucune de ces 11 études ne porte sur la psychiatrie. Là, c’est une extension.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'À votre prochain appel pour un patient qui vous inquiète.',
    etapes: [
      'Préparer quatre phrases : situation, antécédents, évaluation, demande. C’est la méthode [[saed|SAED]].',
      'Commencer par : « Je suis inquiet. »',
      'Faire redire la décision, avec l’heure.',
    ],
    bilan: 'Votre demande a-t-elle été comprise du premier coup ?',
  },
  lecture: [
    {
      id: 'formation',
      titre: 'Former l’équipe, ensemble',
      resume: 'Des progrès à chaque niveau, avec prudence sur la mortalité.',
      lines: [
        'Une [[meta-analyse]] porte sur la formation au travail d’équipe en santé.',
        'Les avis des participants et l’apprentissage progressent. Les pratiques et les résultats aussi.',
        'Les programmes qui incluent un retour d’information marchent moins bien.',
        'Une étude a suivi la chirurgie de 108 hôpitaux, aux États-Unis.',
        'Le bloc opératoire adopte une formation au travail d’équipe. Elle associe briefings, débriefings et listes de contrôle.',
        'La mortalité baisse de 18 % en 1 an. Ce résultat concerne les 74 hôpitaux formés.',
        'Dans les 34 autres, elle a baissé de 7 %.',
        'Les hôpitaux n’ont pas été tirés au sort : d’autres causes restent possibles.',
      ],
      sources: ['hughes-2016', 'neily-2010'],
    },
    {
      id: 'saed',
      titre: 'L’appel en quatre phrases',
      resume: 'Situation, antécédents, évaluation, demande.',
      lines: [
        'La Haute Autorité de santé propose la méthode [[saed|SAED]] depuis 2014.',
        'Situation : ce qui se passe maintenant.',
        'Antécédents : ce qu’il faut savoir du patient.',
        'Évaluation : ce que vous en pensez.',
        'Demande : ce que vous attendez, et pour quand.',
        '**Ce que montrent les études**',
        'Une revue réunit 11 études sur la version anglaise de cette méthode. Elles sont très différentes.',
        'Sur 26 critères mesurés pour les patients, 8 sont nettement améliorés.',
        '11 sont décrits comme améliorés, sans calcul pour le vérifier. 6 ne changent pas. 1 est moins bon.',
        'La plupart de ces études sont de faible qualité.',
        'La preuve reste au mieux modérée. Elle concerne surtout les appels des infirmiers aux médecins.',
        'Aucune de ces 11 études ne porte sur la psychiatrie. Là, c’est une extension.',
      ],
      sources: ['has-saed-2014', 'muller-2018'],
    },
    {
      id: 'alerter',
      titre: 'Oser alerter',
      resume: 'Hésiter à parler contribue aux erreurs.',
      lines: [
        'Une revue réunit 26 études sur la prise de parole des soignants.',
        'Hésiter à dire une inquiétude peut contribuer aux erreurs de communication.',
        'Le risque perçu pour le patient compte. L’attitude des responsables et la peur des réactions comptent aussi.',
        'Une formation peut améliorer la prise de parole.',
        'Choisir ensemble une phrase comme « Je suis inquiet pour ce patient ».',
        'Et une réponse admise par tous : « Merci. Dis-m’en plus. »',
        'Voir aussi la fiche « Autorité, influence et sécurité psychologique ».',
      ],
      sources: ['okuyama-2014'],
    },
    {
      id: 'crise',
      titre: 'Diriger en crise',
      resume: 'Une personne dirige, et parle à voix haute.',
      lines: [
        'Une revue porte sur le travail d’équipe en réanimation, surtout en [[simulation]].',
        'Deux difficultés accompagnent les défauts de réanimation. L’équipe tarde à se constituer ou manque de direction.',
        'Former l’équipe au leadership améliore ensuite sa performance.',
        '**En pratique**',
        'Une seule personne dirige, et le dit : « Je dirige. »',
        'Elle dit la situation, la priorité, et qui fait quoi.',
        'Une seule personne parle au patient. Des collègues restent à portée.',
        'Arme ou danger immédiat ? Se mettre à l’abri, appeler du renfort et le 17.',
        'Ces gestes sont des [[praticien|avis de praticiens]], sans essai.',
      ],
      sources: ['hunziker-2011', 'richmond-2012'],
    },
  ],
  exemples: [
    {
      id: 'appel-nuit',
      contexte: 'equipe-soignante',
      titre: 'L’appel de nuit',
      situation: [
        'Il est 23 h. Un patient du lit 12 crie. Il refuse son traitement, et dit qu’il ne le supporte plus.',
        'Malo, infirmier de nuit, appelle Rose, interne de garde.',
      ],
      maladroit: {
        lines: ['Malo appelle. « Allô, c’est Malo… Le patient de la 12 ne va pas bien. Il est bizarre. Je ne sais pas trop… »'],
        suite: ['Rose pose dix questions.', 'Elle arrive une heure plus tard, sans ce qu’il faut.'],
      },
      reussi: {
        lines: [
          'Malo : « Le patient du lit 12 crie depuis 22 h. Il dit qu’il ne supporte plus son traitement. »',
          '« Il a arrêté son traitement il y a trois jours. »',
          '« Il n’est pas violent, mais il veut partir. »',
          '« Peux-tu venir dans les vingt minutes ? »',
        ],
        suite: ['Rose arrive en quinze minutes, avec ce qu’il faut.'],
      },
      debrief: [
        'Sans ordre, l’essentiel restait caché : la demande manquait.',
        'Quatre phrases ont donné à Rose ce qu’il fallait pour décider.',
        'La demande, avec un délai, a fixé l’urgence.',
      ],
    },
    {
      id: 'agitation',
      contexte: 'equipe-soignante',
      titre: 'Le patient agité',
      situation: [
        'Dans la salle commune, un patient renverse une table et crie.',
        'D’autres patients sont présents.',
        'Trois soignants arrivent en même temps.',
      ],
      maladroit: {
        lines: ['Les trois soignants parlent au patient en même temps.', 'Chacun donne une consigne différente.'],
        suite: ['Le patient s’agite plus fort.', 'Un autre patient prend peur et s’enfuit dans le couloir.'],
      },
      reussi: {
        lines: [
          'La cadre, à voix haute : « Je dirige. Priorité : mettre les autres patients à l’abri. »',
          '« Inès, tu accompagnes les autres patients. Malo, toi seul parles au patient. Je reste à côté. »',
          'Malo parle calmement au patient, à distance : « Qu’est-ce qui se passe ? De quoi avez-vous besoin ? »',
          'Le patient : « Quelqu’un a pris mon téléphone. »',
        ],
        suite: ['Le patient se calme en quelques minutes : [[desescalade|désescalade]], sans contrainte.', 'Le lendemain, Malo revient parler avec lui de ce qui s’est passé.', 'L’équipe fait aussi un débriefing de dix minutes.'],
      },
      debrief: [
        'Trois voix à la fois ont ajouté du bruit à la crise.',
        'Une personne qui dirige, à voix haute, a réparti les rôles.',
        'Une seule voix, et une question sur son besoin, ont permis l’apaisement.',
      ],
    },
    {
      id: 'demo',
      contexte: 'startup',
      titre: 'La démonstration au client',
      situation: [
        'L’équipe de Sam montre son logiciel à une clinique, à 14 h.',
        'Trois personnes présentent.',
      ],
      maladroit: {
        lines: ['Chacun prépare sa partie seul.', 'À 14 h 10, la connexion de la clinique bloque le logiciel.'],
        suite: ['Tout le monde cherche une solution en même temps.', 'La démonstration s’arrête.'],
      },
      reussi: {
        lines: [
          'À 13 h 45, un briefing de cinq minutes.',
          'Qui présente quoi. Ce qui peut mal tourner : la connexion.',
          'La solution prévue : une version qui marche sans connexion.',
        ],
        suite: ['La connexion bloque à 14 h 10.', 'Léo lance la version prévue. La démonstration continue.'],
      },
      debrief: [
        'Sans briefing, personne ne savait qui faisait quoi en cas de problème.',
        'Nommer le risque avant a préparé la réponse.',
        'Le briefing vient du soin, il sert aussi ailleurs.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Avant la garde',
        faire: ['Un briefing : qui fait quoi, quels risques, qui appeler.'],
        eviter: ['Commencer sans savoir qui fait quoi.'],
      },
      {
        situation: 'Pour alerter',
        faire: ['Situation, antécédents, évaluation, demande.', '« Je suis inquiet pour ce patient. »'],
        eviter: ['Appeler sans dire ce que vous demandez.', 'Garder une inquiétude pour soi.'],
      },
      {
        situation: 'En crise',
        faire: ['Une personne dirige, à voix haute.', 'Une seule voix pour le patient.'],
        eviter: ['Plusieurs chefs en même temps.', 'Des consignes qui se contredisent.'],
      },
    ],
  },
  diapos,
};
