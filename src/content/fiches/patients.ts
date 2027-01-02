import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 19, contextes : avec les patients, refus de soins, colère, agitation.
 *
 * Résumés PubMed lus le 18 décembre 2026 : Lundahl et coll. (2013) ; Magill et coll. (2018) ; Du et coll. (2017, Cochrane) ;
 * Richmond et coll. (2012) ; Garriga et coll. (2016) ; Kleinman, Eisenberg et Good (1978) ; Lewis-Fernández et coll. (2017).
 * La désescalade repose sur des consensus d'experts : aucun essai randomisé (Cochrane), c'est écrit sur la page.
 * La recommandation HAS de 2017 sur l'isolement et la contention n'a pas pu être ouverte : elle n'est pas citée.
 * La page renvoie donc au protocole de l'établissement et au cadre légal, sans les détailler.
 * Relu après la relecture du 18 décembre : aucune cause tirée de Magill (corrélations), « avantage modeste » (Lundahl).
 * Une fiche de contexte renvoie aux gestes du cycle sans les réexpliquer.
 * Relecture scientifique du 25 décembre 2026 : exceptions au refus, risque suicidaire, sécurité face à l’agitation.
 */

const gestes: Geste[] = [
  {
    id: 'raisons',
    texte:
      'Chercher ses raisons sans le forcer. « Qu’est-ce qui vous gêne dans ce traitement ? Qu’est-ce qui compte pour vous ? » C’est l’[[entretien-motivationnel|entretien motivationnel]]. Une méta-analyse en médecine le soutient. Le refus d’un traitement en psychiatrie n’y est pas étudié à part.',
    court: 'Chercher ses raisons à lui, sans forcer.',
    preuve: 'C',
    sources: ['lundahl-2013', 'magill-2018'],
  },
  {
    id: 'libre',
    texte:
      'Le patient reste libre de dire non, et de changer d’avis. C’est la loi. La loi prévoit des exceptions, notamment les soins psychiatriques sans consentement. En urgence vitale, le patient peut être incapable de s’exprimer. Des règles particulières concernent les mineurs et les majeurs protégés. Son refus met sa vie en danger ? Réexpliquer et vérifier sa compréhension sans le forcer. Il doit alors redire sa décision après un délai raisonnable. Risque suicidaire : demander vite un avis psychiatrique. Danger immédiat : appeler le 15. Annoncer clairement toute décision imposée. Expliquer sa raison et les droits du patient. Une contrainte présentée comme un choix est une manipulation.',
    court: 'Libre de dire non, ou contrainte dite clairement.',
    preuve: 'D',
    sources: ['cnom-consentement', 'aphp-refus', 'sante-gouv-suicide', 'combalbert-furtos-mery-2020'],
  },
  {
    id: 'agitation',
    texte:
      'Face à l’agitation, protéger d’abord chacun et rechercher une cause médicale. Puis apaiser par la parole, dans un lieu plus calme. La contention vient en dernier recours.',
    court: 'Agitation : sécurité, cause médicale, puis la parole.',
    preuve: 'D',
    sources: ['garriga-2016', 'richmond-2012', 'du-2017'],
  },
  {
    id: 'modele',
    texte:
      'Demander comment le patient voit son trouble : « Comment l’appelez-vous ? D’où vient-il, selon vous ? Que craignez-vous ? Qu’attendez-vous du soin ? »',
    court: '« Comment l’appelez-vous ? D’où vient-il ? »',
    preuve: 'C',
    sources: ['kleinman-1978', 'lewis-fernandez-2017'],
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
    titre: 'Avec les patients',
    puces: ['Refus de soins, colère, agitation.'],
    notes:
      'Négocier suppose que le patient reste libre de refuser. Une décision imposée exclut la négociation. Le patient doit le savoir.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Les raisons du patient',
    puces: ['Argumenter peut nourrir le refus.', 'Chercher ses raisons à lui ouvre des options.'],
    etapes: 2,
    notes:
      'En médecine, 48 essais montrent un avantage modeste de l’entretien motivationnel. Le soignant cherche avec le patient ses propres raisons de changer. Une autre méta-analyse examine les gestes contraires à cette approche. Les patients défendent alors plus souvent leur ancienne habitude. Ce lien est faible, et ne prouve pas une cause.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Refus, colère, agitation',
    puces: [puce('raisons'), puce('libre'), puce('agitation')],
    etapes: 3,
    notes:
      'Premier geste : chercher les raisons du patient, sans le forcer. Deuxièmement, le patient peut refuser, sauf exceptions prévues par la loi. En cas de risque suicidaire, demandez vite un avis psychiatrique. Si la décision est imposée, dites-le, avec la raison et ses droits. Troisièmement, face à l’agitation, protéger chacun et rechercher une cause médicale. Puis dialoguer. Réserver la contention au dernier recours. Ce troisième geste repose sur des consensus d’experts. En 2017, une revue Cochrane ne trouve aucun essai randomisé.',
  },
  {
    id: 'refus',
    gabarit: 'schema',
    titre: 'Un refus de traitement, deux réponses',
    media: { type: 'illustration', ref: 'refus-traitement' },
    notes:
      'Cas fictif. Un patient veut arrêter un traitement qui le fait grossir. Première façon. La psychiatre argumente, et le patient se ferme. Seconde façon. Elle explore ce qui le gêne puis ses priorités. Il a pris dix kilos, et il veut garder son travail. Ils comparent trois options, et il choisit.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour aller plus loin',
    puces: [puce('modele'), 'La désescalade : une bonne pratique, sans essai.'],
    etapes: 2,
    notes:
      'Comment le patient nomme-t-il son trouble ? À quoi l’attribue-t-il ? Que craint-il et qu’attend-il ? Dans 6 pays, un entretien similaire plus long paraît faisable et utile. Les preuves sur la désescalade restent limitées. En 2017, une revue Cochrane ne trouve aucun essai randomisé. C’est une bonne pratique, recommandée par des experts.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'L’attente aux urgences',
    puces: [
      '« Calmez-vous, monsieur. »',
      'Le patient crie plus fort.',
      '« Trois heures, c’est long. Je reviens dans dix minutes. »',
      'Elle revient à l’heure. Il attend, assis.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Un patient attend depuis trois heures aux urgences, et crie à l’accueil. L’infirmière lui demande de se calmer. Il crie plus fort. Cette fois, elle s’assoit à distance et reconnaît l’attente. Elle annonce son heure de retour et la respecte. Elle ne promet que ce qui dépend d’elle.',
  },
  {
    id: 'video-refus',
    gabarit: 'video',
    titre: 'Un refus de traitement, pas à pas',
    media: { type: 'video', ref: 'traitement-poids' },
    notes:
      'La vidéo dure moins de deux minutes, sans son. D’abord, la psychiatre argumente, et le patient arrête seul son traitement. Puis quatre étapes. Chercher ses raisons à lui : les dix kilos. Demander ce qui compte pour lui : garder son travail. Proposer plusieurs options. Lui laisser le choix. Un mois plus tard, il revient au rendez-vous. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      '« Qu’est-ce qui vous gêne ? »',
      'Dire clairement ce qui est imposé.',
      'Une seule voix, calme.',
      'Argumenter pour convaincre.',
      'Promettre ce qui ne dépend pas de vous.',
      '« Calmez-vous. »',
    ],
    notes:
      'À faire : demander ce qui gêne le patient. Dire clairement ce qui est imposé, et pourquoi. Face à l’agitation, une seule voix, calme. À éviter : argumenter pour convaincre. Promettre ce qui ne dépend pas de vous. Dire « calmez-vous », qui ne calme personne.',
  },
];

export const fichePatients: Fiche = {
  id: 'avec-les-patients',
  titre: 'Avec les patients : refus de soins, colère, agitation',
  court: 'Patients',
  volet: 'pratique',
  phase: 'contextes',
  essentiel: {
    idee: ['Le patient peut refuser, sauf exceptions prévues par la loi.', 'Chercher ses raisons à lui, et dire clairement ce qui est imposé.'],
    gestes,
  },
  illustration: {
    id: 'refus-traitement',
    src: 'scenes/refus.webp',
    titre: 'Un refus de traitement, deux réponses',
    contexte: 'Un patient veut arrêter un traitement qui le fait grossir.',
    alt: 'Un patient et la psychiatre, assis face à face. Le patient explique, une main ouverte. La psychiatre l’écoute, son carnet fermé sur les genoux. Sur la table, trois cartes : les options à comparer. Le message : chercher les raisons du patient.',
    autre: {
      titre: 'Convaincre',
      echange: [
        { geste: 'La psychiatre argumente', mots: '« Vous devez le prendre, sinon vous rechuterez. »' },
        { geste: 'Le patient refuse', mots: '« Je ne le prendrai pas. »' },
      ],
      suite: 'Le patient défend son refus. Il ne revient pas.',
    },
    titreEchange: 'Chercher ses raisons à lui',
    echange: [
      { geste: 'La psychiatre demande ce qui gêne', mots: '« Qu’est-ce qui vous gêne dans ce traitement ? »' },
      { geste: 'Le patient répond', mots: '« J’ai pris dix kilos. »' },
      { geste: 'La psychiatre demande ce qui compte', mots: '« Et qu’est-ce qui compte pour vous, en ce moment ? »' },
      { geste: 'Le patient répond', mots: '« Garder mon travail. »' },
    ],
    suite: 'Ils comparent trois options. Le patient choisit.',
    repere: 'En médecine, 48 essais montrent un avantage modeste de l’[[entretien-motivationnel|entretien motivationnel]]. Les gestes contraires accompagnent une défense plus fréquente de l’habitude. Le lien reste faible.',
    legende: 'Cas fictif. Lundahl et coll., 2013. Magill et coll., 2018.',
    conclusion: 'Explorer ses raisons ouvre des possibilités. Le patient garde le choix.',
  },
  video: {
    id: 'traitement-poids',
    src: 'videos/refus-traitement.mp4',
    poster: 'videos/refus-traitement.jpg',
    portrait: { src: 'videos/refus-traitement-portrait.mp4', poster: 'videos/refus-traitement-portrait.jpg' },
    title: 'Le traitement qui fait grossir : un refus, repris avec le patient',
    // Repères recalés sur tools/art/videos/refus_traitement.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 6,
        label: 'Avant',
        title: 'Avant : argumenter',
        lines: [
          'Un patient stabilisé depuis un an a pris dix kilos. Il veut arrêter son traitement.',
          'La psychiatre : « Vous devez le prendre, sinon vous rechuterez. » Le patient : « Je ne le prendrai pas. »',
          'Il arrête seul, et ne revient pas au rendez-vous suivant.',
        ],
      },
      {
        t: 29.2,
        label: 'Ses raisons',
        title: 'Étape 1 : chercher ses raisons à lui',
        lines: ['La psychiatre : « Qu’est-ce qui vous gêne dans ce traitement ? » Le patient : « Les dix kilos. »'],
      },
      {
        t: 44.8,
        label: 'Ce qui compte',
        title: 'Étape 2 : demander ce qui compte pour lui',
        lines: ['« Et qu’est-ce qui compte pour vous, en ce moment ? » Le patient : « Garder mon travail. »'],
      },
      {
        t: 61.7,
        label: 'Options',
        title: 'Étape 3 : proposer plusieurs options',
        lines: ['Ensemble, ils écrivent 3 options. Réduire la dose, changer de traitement ou prévoir un suivi diététique.'],
      },
      {
        t: 74.2,
        label: 'Son choix',
        title: 'Étape 4 : lui laisser le choix',
        lines: ['« C’est vous qui choisissez. » Le patient choisit de changer de traitement. Un contrôle est prévu dans 1 mois.'],
      },
      {
        t: 92.6,
        label: 'Après',
        title: 'Après : il revient au rendez-vous',
        lines: [
          'Un mois plus tard, il revient au rendez-vous.',
          'Chercher ses raisons, sans forcer : l’entretien motivationnel, une méta-analyse, avantage modeste. Laisser le choix au patient est un principe de soin. La loi le prévoit, sauf exceptions.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'Quand un patient refuse un soin.',
    etapes: [
      'Lui demander ce qui le gêne dans ce soin.',
      'Redire ses raisons avec ses propres mots.',
      'Préciser les choix possibles et les décisions déjà prises.',
    ],
    bilan: 'Avez-vous appris une raison que vous ne connaissiez pas ?',
  },
  lecture: [
    {
      id: 'motivationnel',
      titre: 'L’entretien motivationnel',
      resume: 'Un avantage modeste, dans 48 essais.',
      lines: [
        'L’[[entretien-motivationnel|entretien motivationnel]] cherche avec le patient ses propres raisons de changer.',
        'Une [[meta-analyse]] réunit 48 [[essai-randomise|essais randomisés]] en médecine. Elle regroupe plus de 9 600 personnes.',
        'L’avantage est modeste.',
        'Il tient aussi en consultation brève.',
        'Il est faible pour les troubles alimentaires et certains résultats médicaux.',
        'Une autre méta-analyse regarde ce qui se dit en séance.',
        'Avec l’entretien motivationnel, les patients parlent davantage en faveur du changement.',
        'Ils vont aussi avec plus de paroles qui défendent l’ancienne habitude.',
        'Les gestes contraires sont aussi associés à ces paroles. Le lien reste faible.',
        'Ce sont des liens. Ils ne prouvent pas une cause.',
        'Des praticiens décrivent le même piège en consultation : contre-argumenter entretient le refus.',
        'Combalbert, Furtos et Mery conseillent de nommer l’objectif commun. Il doit réunir soignant et patient.',
      ],
      sources: ['lundahl-2013', 'magill-2018', 'combalbert-furtos-mery-2020'],
    },
    {
      id: 'agitation',
      titre: 'Face à l’agitation',
      resume: 'Une bonne pratique, recommandée par des experts, sans essai.',
      lines: [
        'Deux [[consensus-experts|consensus d’experts]] vont dans le même sens.',
        'Chercher d’abord une cause médicale.',
        'Puis la [[desescalade|désescalade]] par la parole, et un lieu aménagé.',
        'Un consensus décrit 3 étapes. Entrer en contact, chercher ensemble, puis apaiser.',
        'Protéger chacun et aider le patient à reprendre le contrôle.',
        'La [[contention]] vient en dernier recours.',
        '**La sécurité d’abord**',
        'Rester à deux longueurs de bras, avec une sortie libre pour chacun.',
        'Une seule personne parle au patient. Des collègues restent à portée.',
        'Arme ou danger immédiat ? Se mettre à l’abri, appeler du renfort et le 17.',
        'D’après des praticiens : une seule voix, un ton calme, un vrai choix. « Vous préférez parler ici, ou dans le bureau ? »',
        'L’isolement et la contention doivent respecter la loi et le protocole local. Cette fiche ne les détaille pas.',
        '**Les limites**',
        'En 2017, une revue Cochrane recherche des essais randomisés sur la désescalade. Elle n’en a trouvé aucun.',
        'C’est une bonne pratique, sans preuve par essai.',
      ],
      sources: ['garriga-2016', 'richmond-2012', 'du-2017'],
    },
    {
      id: 'modele',
      titre: 'Comment le patient voit son trouble',
      resume: 'Quatre questions, et un entretien testé dans six pays.',
      vitesse: 'complet',
      lines: [
        'Un texte de 1978 distingue 2 points de vue. Le médecin décrit la maladie. Le patient raconte comment il la vit.',
        'Il propose de recueillir la façon dont le patient explique sa maladie.',
        'Par exemple : « Comment l’appelez-vous ? D’où vient-il, selon vous ? Que craignez-vous ? Qu’attendez-vous du soin ? »',
        'Six pays ont testé un entretien similaire plus long. L’étude réunit 318 patients et 75 cliniciens.',
        'Il a été jugé faisable, acceptable et utile.',
        'Il prend moins de temps après un premier usage.',
        'Son effet sur la santé des patients reste peu étudié.',
        'Les praticiens recommandent de prendre au sérieux les croyances du patient. Elles peuvent différer profondément de celles du soignant.',
      ],
      sources: ['kleinman-1978', 'lewis-fernandez-2017', 'combalbert-furtos-mery-2020'],
    },
    {
      id: 'cycle',
      titre: 'Les gestes du cycle, avec un patient',
      resume: 'Les mêmes gestes, avec un patient libre de dire non.',
      lines: [
        'Avant : repérer son propre état. Voir la fiche « Le stress : repérer son état, redescendre ou se relancer ».',
        'Pendant : écouter et vérifier. Voir la fiche « Écouter et vérifier ».',
        'Sous pression, éviter de céder pour calmer l’autre. Promettre uniquement ce qui dépend de vous. Voir la fiche « Tenir sous pression ».',
        'Toujours : la vérité, même quand elle gêne. Voir la fiche « Honnêteté, confiance et filtre éthique ».',
        'Pour conclure : faire redire ce qui est décidé. Voir la fiche « Un engagement clair ».',
      ],
      sources: [],
    },
  ],
  exemples: [
    {
      id: 'poids',
      contexte: 'patients',
      titre: 'Le traitement qui fait grossir',
      situation: [
        'Un patient stabilisé depuis un an veut arrêter son traitement.',
        'Il a pris dix kilos.',
      ],
      maladroit: {
        lines: ['La psychiatre : « Vous devez le prendre, sinon vous rechuterez. »', 'Le patient : « Je ne le prendrai pas. »'],
        suite: ['Il arrête seul son traitement.', 'Il ne revient pas au rendez-vous suivant.'],
      },
      reussi: {
        lines: [
          'La psychiatre : « Qu’est-ce qui vous gêne dans ce traitement ? »',
          'Le patient : « Les dix kilos. »',
          '« Et qu’est-ce qui compte pour vous, en ce moment ? » « Garder mon travail. »',
          'Elle propose 3 options. Réduire la dose, changer de traitement ou prévoir un suivi diététique.',
        ],
        suite: ['Le patient choisit de changer de traitement. Un contrôle est prévu dans 1 mois.', 'Il revient au rendez-vous.'],
      },
      debrief: [
        'Ici, argumenter a fermé la discussion.',
        'Le patient évoque son poids et son travail. Ses priorités ouvrent la discussion.',
        'Le choix est resté au patient.',
      ],
    },
    {
      id: 'attente',
      contexte: 'patients',
      titre: 'L’attente aux urgences',
      situation: [
        'Un patient attend depuis trois heures aux urgences.',
        'Il crie à l’accueil : « Personne ne s’occupe de moi ! »',
      ],
      maladroit: {
        lines: ['L’infirmière, debout : « Calmez-vous, monsieur. Il y a d’autres patients. »'],
        suite: ['Le patient crie plus fort.', 'La sécurité est appelée.'],
      },
      reussi: {
        lines: [
          'L’infirmière s’assoit, à distance : « Vous attendez depuis trois heures. C’est long. »',
          '« Je vais voir où en est votre dossier. Je reviens dans dix minutes. »',
          'Elle revient à l’heure : « Le médecin a encore deux patients avant vous. Je repasse vous voir dans une demi-heure. Voulez-vous de l’eau ? »',
          'Le patient : « Oui, merci. Et dites-moi si ça change. »',
        ],
        suite: ['Le patient attend, assis.', 'L’infirmière repasse à l’heure dite.'],
      },
      debrief: [
        '« Calmez-vous » a nié sa colère.',
        'Nommer l’attente a reconnu un fait vrai.',
        'Elle promet seulement ce qui dépend d’elle. Elle reviendra dire ce qu’elle sait.',
      ],
    },
    {
      id: 'nerfs',
      contexte: 'patients',
      titre: 'Les nerfs fatigués',
      situation: [
        'Une patiente dort mal depuis des mois.',
        'Elle refuse le traitement proposé, et demande des vitamines.',
      ],
      maladroit: {
        lines: ['Le médecin : « Les vitamines ne servent à rien pour ça. »'],
        suite: ['La patiente part sans traitement.', 'Elle ne revient pas.'],
      },
      reussi: {
        lines: [
          'Le médecin : « Comment appelez-vous ce qui vous arrive ? »',
          'La patiente : « Mes nerfs sont fatigués. »',
          '« Que craignez-vous avec ce traitement ? » « De ne plus pouvoir m’en passer. »',
          'Le médecin explique le risque. Il propose une courte durée et prévoit l’arrêt.',
        ],
        suite: ['La patiente accepte un essai de quatre semaines.'],
      },
      debrief: [
        'Contredire son idée a coupé l’échange.',
        'Ses mots, « les nerfs fatigués », ont donné une prise.',
        'La vraie crainte était la dépendance : elle a pu être traitée.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Un refus de soins',
        faire: ['« Qu’est-ce qui vous gêne ? »', 'Proposer plusieurs options.'],
        eviter: ['Argumenter pour convaincre.', 'Présenter une contrainte comme un choix.'],
      },
      {
        situation: 'Un patient en colère',
        faire: ['Nommer un fait vrai : l’attente, la douleur.', 'Une promesse précise, tenue.'],
        eviter: ['« Calmez-vous. »', 'Promettre ce qui ne dépend pas de vous.'],
      },
      {
        situation: 'Un patient agité',
        faire: ['Une cause médicale d’abord.', 'Une seule voix, calme, à distance.'],
        eviter: ['Plusieurs voix à la fois.', 'La contention en premier.'],
      },
    ],
  },
  diapos,
};
