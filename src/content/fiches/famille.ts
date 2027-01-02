import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 20, contextes : en famille, le couple et les enfants.
 *
 * Résumés PubMed lus le 18 décembre 2026 : Carrère et Gottman (1999) ; Pinquart (2017) ; Pinquart et Kauser (2018) ;
 * Leijten et coll. (2019) ; Gershoff et Grogan-Kaylor (2016) ; van Dijk et coll. (2020, avec sa correction) ;
 * Ollendick et coll. (2016). Heyman et Slep (2001), lu pendant la recherche (recherche/07).
 * Les travaux de Gottman sont des corrélations, et leurs prédictions de divorce n'avaient pas été vérifiées sur d'autres couples :
 * aucun chiffre « à 90 % », ni « 5 pour 1 », ni « quatre cavaliers » comme loi.
 * Relu après la relecture du 18 décembre : réserve sur les violences conjugales (3919), niveaux et extensions signalés.
 * Une fiche de contexte renvoie aux gestes du cycle sans les réexpliquer.
 * Relecture scientifique du 25 décembre 2026 : peur et violence sortent de la négociation ; 3919, 119, 17, 112, 114, 116 006.
 */

const gestes: Geste[] = [
  {
    id: 'entree',
    texte:
      'Commencer par un fait, un ressenti et une demande. « Je suis épuisé ce soir. J’aimerais partager le rangement avec toi. » Le début d’une dispute va avec la suite. Si vous avez peur de l’autre, ne négociez pas : demandez de l’aide.',
    court: 'Un fait, un ressenti, une demande.',
    preuve: 'C',
    sources: ['carrere-gottman-1999'],
  },
  {
    id: 'regle',
    texte:
      'Écouter l’enfant et maintenir la règle. « Je comprends que tu veuilles encore jouer. Les écrans s’arrêtent à 19 h. » Chaleur et cadre vont avec un peu moins de troubles du comportement. C’est un lien, dans les deux sens.',
    court: 'Écouter, et garder la règle.',
    preuve: 'A',
    sources: ['pinquart-2017', 'pinquart-kauser-2018'],
  },
  {
    id: 'compliment',
    texte:
      'Relever précisément ce qui va bien. « Tu as rangé tes chaussures sans que je le demande. Merci. » Et appliquer une conséquence logique, liée à l’acte, sans violence.',
    court: 'Un compliment précis, une conséquence logique.',
    preuve: 'A',
    sources: ['leijten-2019'],
  },
  {
    id: 'jamais-frapper',
    texte:
      'Ne jamais frapper. La fessée va avec plus de risques pour l’enfant. En cas de forte colère, les praticiens conseillent une pause. Mettre d’abord l’enfant en sécurité, puis annoncer la pause. « Je suis trop en colère pour parler. Je reviens dans cinq minutes. »',
    court: 'Jamais de tape : une pause annoncée.',
    preuve: 'A',
    sources: ['gershoff-2016'],
  },
  {
    id: 'trois-temps',
    texte:
      'Votre enfant de 7 à 14 ans s’oppose souvent ? Essayer cette discussion en 3 temps. « J’ai remarqué que… » « Qu’est-ce qui est difficile pour toi ? » « Comment s’y prendre, pour toi et pour moi ? »',
    court: 'Remarquer, demander, chercher ensemble.',
    preuve: 'C',
    sources: ['ollendick-2016'],
    vitesse: 'complet',
  },
  {
    id: 'hors-du-milieu',
    texte:
      'Garder l’enfant hors des conflits d’adultes. Ne lui confier aucun message ni dénigrer l’autre parent devant lui. Le conflit entre parents séparés va avec plus de difficultés chez l’enfant.',
    court: 'L’enfant reste hors du conflit des adultes.',
    preuve: 'A',
    sources: ['van-dijk-2020'],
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
    titre: 'En famille',
    puces: ['Le couple, les enfants.'],
    notes:
      'En famille, négocier ne veut pas dire gagner contre ses proches. Préserver le lien et garder la maîtrise de ses réactions sous tension.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Commencer sans attaque, garder le cadre',
    puces: ['Avec le conjoint : un fait, un ressenti, une demande.', 'Avec l’enfant : chaleur, et une règle qui tient.'],
    etapes: 2,
    notes:
      'Chez les jeunes couples, le début des disputes donne une indication. Il est lié à l’évolution de leur relation. Avec chaleur et règles claires, les troubles du comportement semblent légèrement moindres. Ce sont des corrélations, avec de petits effets.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Quatre gestes',
    puces: [puce('entree'), puce('regle'), puce('compliment'), puce('jamais-frapper')],
    etapes: 4,
    notes:
      'Commencer le désaccord par un fait, un ressenti et une demande. Deuxième : avec un enfant, écouter et garder la règle. Troisième : un compliment précis, et une conséquence logique annoncée puis appliquée. Les chercheurs ont analysé 154 essais de programmes pour parents. Ils associent ces techniques à de meilleurs résultats. Quatrième : ne jamais frapper. Trop en colère, des praticiens conseillent une pause annoncée. En France, pour un enfant en danger : le 119.',
  },
  {
    id: 'entree',
    gabarit: 'schema',
    titre: 'Le même désaccord, deux façons de commencer',
    media: { type: 'illustration', ref: 'deux-entrees' },
    notes:
      'Cas fictif. Jo rentre épuisé, la maison est en désordre. Première façon. Jo attaque : « Tu ne fais jamais rien. » Alix contre-attaque, et la dispute monte. Seconde façon. Jo dit un fait, un ressenti et une demande. Le partage est fait en cinq minutes. Une étude a suivi 124 jeunes couples. Le début des disputes était lié à l’avenir du couple. Mais ces prédictions de divorce n’avaient pas été vérifiées sur d’autres couples. C’est un repère. Ce n’est pas un verdict. Si l’autre vous fait peur, ce conseil ne convient pas. En France, le 3919 écoute les femmes victimes de violences. En danger immédiat : le 17 ou le 112.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour aller plus loin',
    puces: [puce('trois-temps'), puce('hors-du-milieu')],
    etapes: 2,
    notes:
      'Votre enfant de 7 à 14 ans s’oppose souvent ? Décrire les faits, puis chercher ce qui le gêne. Enfin, choisir ensemble comment faire. Un essai porte sur des jeunes avec un trouble oppositionnel. La méthode fait aussi bien que l’entraînement classique des parents. Et après une séparation, gardez l’enfant hors du conflit des adultes.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'Les écrans du soir',
    puces: [
      '« Arrête tout de suite, ou je te prive de tout ! »',
      'Mia hurle. La menace n’est pas tenue.',
      '« Je comprends. Les écrans s’arrêtent à 19 h. »',
      'Mia râle, puis range avec Alix.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Mia, 8 ans, joue sur la tablette à 19 h. Première version : Alix crie et menace de tout lui retirer, puis cède. Cette fois, Alix reconnaît l’envie de Mia. Alix rappelle la règle connue et reste pour ranger avec elle. Le lendemain, Alix la félicite d’avoir arrêté à l’heure.',
  },
  {
    id: 'video-matin',
    gabarit: 'video',
    titre: 'Le matin tendu, pas à pas',
    media: { type: 'video', ref: 'matin-tendu' },
    notes:
      'La vidéo dure moins de deux minutes, sans son. D’abord, Alix crie le matin, et le retard recommence. Puis quatre étapes, le soir, au calme. Dire ce qu’Alix a remarqué. Demander à Mia ce qui est difficile pour elle. Chercher ensemble comment faire : la solution vient de Mia. Le lendemain, relever ce qui va bien. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Un fait, un ressenti, une demande.',
      'Une règle connue, tenue avec chaleur.',
      'Un compliment précis.',
      '« Tu ne fais jamais rien. »',
      'Une menace qui ne sera pas tenue.',
      'La tape, le cri, l’humiliation.',
    ],
    notes:
      'À faire : commencer par un fait, un ressenti, une demande. Tenir une règle connue, avec chaleur. Relever précisément ce qui va bien. À éviter : les reproches globaux, comme « tu ne fais jamais rien ». Les menaces qui ne seront pas tenues. La tape, le cri, l’humiliation.',
  },
];

export const ficheFamille: Fiche = {
  id: 'en-famille',
  titre: 'En famille : le couple, les enfants',
  court: 'Famille',
  volet: 'pratique',
  phase: 'contextes',
  essentiel: {
    idee: ['Avec le conjoint : commencer sans attaque.', 'Avec l’enfant : de la chaleur, et une règle qui tient.', 'Peur ou violence : ne pas négocier. Demander de l’aide : 3919, 119 ou 17.'],
    gestes,
  },
  illustration: {
    id: 'deux-entrees',
    src: 'scenes/soir.webp',
    titre: 'Le même désaccord, deux façons de commencer',
    contexte: 'Un soir, Jo et Alix rentrent. La maison est en désordre.',
    alt: 'Jo et Alix, un soir, chez eux. La vaisselle attend, le panier de linge déborde. Jo, l’air fatigué, parle calmement, une main sur la poitrine. Alix, le visage ouvert, propose son aide d’une main. Le message : un fait, un ressenti, puis une demande.',
    autre: {
      titre: 'Une attaque',
      echange: [
        { geste: 'Jo attaque', mots: '« Tu ne fais jamais rien dans cette maison. »' },
        { geste: 'Alix contre-attaque', mots: '« Et toi, tu crois que tu fais tout ? »' },
      ],
      suite: 'La dispute monte. Rien n’est rangé.',
    },
    titreEchange: 'Un fait, un ressenti, une demande',
    echange: [
      { geste: 'Jo dit sa fatigue, puis demande', mots: '« Je suis épuisé ce soir. J’aimerais partager le rangement avec toi. »' },
      { geste: 'Alix propose un partage', mots: '« D’accord. Je fais la cuisine, tu fais le linge ? »' },
    ],
    suite: 'Le partage est fait en cinq minutes.',
    repere: 'Une étude a suivi 124 jeunes couples pendant 6 ans. Elle relie leur avenir aux 3 premières minutes d’une dispute. C’est une [[correlation|corrélation]]. Ces prédictions n’avaient pas été vérifiées sur d’autres couples.',
    legende: 'Cas fictif. Carrère et Gottman, 1999. Heyman et Slep, 2001.',
    conclusion: 'Le début d’une dispute va avec la suite. C’est un repère. Ce n’est pas un verdict sur le couple.',
  },
  video: {
    id: 'matin-tendu',
    src: 'videos/matin-tendu.mp4',
    poster: 'videos/matin-tendu.jpg',
    portrait: { src: 'videos/matin-tendu-portrait.mp4', poster: 'videos/matin-tendu-portrait.jpg' },
    title: 'Le matin tendu, repris le soir, au calme',
    // Repères recalés sur tools/art/videos/matin_tendu.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 6,
        label: 'Avant',
        title: 'Avant : crier sur le moment',
        lines: [
          'Chaque matin, Mia, 8 ans, est en retard pour l’école.',
          'Alix crie : « Tu le fais exprès ! Demain, tu te débrouilles ! »',
          'Mia pleure. Le lendemain, même retard.',
        ],
      },
      {
        t: 21,
        label: 'Remarquer',
        title: 'Étape 1 : dire ce que j’ai remarqué',
        lines: ['Le soir, au calme, Alix décrit les faits sans reproche. « J’ai remarqué que les matins sont tendus. »'],
      },
      {
        t: 35.2,
        label: 'Difficile',
        title: 'Étape 2 : demander ce qui est difficile',
        lines: ['Alix : « Qu’est-ce qui est difficile pour toi, le matin ? » Mia : « Je cherche mes affaires partout. »'],
      },
      {
        t: 51.6,
        label: 'Ensemble',
        title: 'Étape 3 : chercher ensemble comment faire',
        lines: ['Alix : « Comment s’y prendre, pour toi et pour moi ? » Mia : « Je prépare mon cartable le soir ! »'],
      },
      {
        t: 68,
        label: 'Merci',
        title: 'Étape 4 : relever ce qui va bien',
        lines: ['Le lendemain, Mia est prête à l’heure. Alix : « Tu étais prête à l’heure. Merci. »'],
      },
      {
        t: 81.2,
        label: 'Après',
        title: 'Après : des matins plus calmes',
        lines: [
          'Mia prépare son cartable le soir. En une semaine, les matins se calment.',
          'Un essai évalue les 3 temps chez des enfants souvent opposants. Ils ont entre 7 et 14 ans. Niveau C.',
          'Une méta-analyse sur les programmes parentaux soutient les encouragements précis. Niveau A.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'Lors du prochain désaccord à la maison.',
    etapes: [
      'Commencer par un fait, sans reproche.',
      'Dire son ressenti, puis sa demande.',
      'Écouter la réponse jusqu’au bout.',
    ],
    bilan: 'La discussion est-elle restée calme dans les premières minutes ?',
  },
  lecture: [
    {
      id: 'couple',
      titre: 'Dans le couple',
      resume: 'Le début d’une dispute va avec la suite. Les prédictions tiennent mal.',
      lines: [
        'Une étude a filmé 124 jeunes couples pendant une dispute.',
        'Le climat des 3 premières minutes était lié au devenir du couple. Le suivi portait sur 6 ans.',
        'C’est une [[correlation|corrélation]] : la cause n’est pas démontrée.',
        '**Les limites**',
        'Des chiffres comme « 90 % de divorces prédits » circulent.',
        'Ces prédictions n’avaient pas été vérifiées sur d’autres couples.',
        'Un modèle classait correctement 90 % des cas dans un groupe. Sur un autre groupe, ce taux tombe à environ 69 %.',
        'Dans cette démonstration, seulement 29 % des divorces annoncés se sont produits.',
        'En pratique : un début sans attaque est un repère utile. Ce n’est pas un verdict.',
        '**Si vous avez peur**',
        'Ces conseils supposent deux personnes en sécurité. Ils ne conviennent pas si vous avez peur de votre conjoint.',
        'La violence ne se négocie pas.',
        'En danger immédiat : le 17 ou le 112.',
        'Difficulté à entendre ou à parler au téléphone : le 114.',
        'En France, le 3919 écoute et oriente les femmes victimes de violences. Leur entourage peut aussi appeler.',
        'C’est gratuit, anonyme, à toute heure. Ce n’est pas un numéro d’urgence.',
        'Pour toute victime, femme ou homme : le 116 006, l’aide aux victimes. C’est gratuit, 7 jours sur 7.',
        'Dans un autre pays : chercher les numéros d’aide locaux.',
      ],
      sources: ['carrere-gottman-1999', 'heyman-slep-2001', 'info-gouv-3919', 'justice-116006', 'solidarites-contacts'],
    },
    {
      id: 'enfants',
      titre: 'Avec les enfants : chaleur et cadre',
      resume: 'Chaleur et cadre, dans toutes les régions étudiées.',
      lines: [
        'Une [[meta-analyse]] réunit 1 435 études.',
        'Trois éléments accompagnent des troubles du comportement un peu moins fréquents. Les parents montrent de l’affection, fixent des règles et laissent de l’autonomie.',
        'Les troubles sont surtout associés aux contrôles durs ou psychologiques. Le chantage affectif en est un exemple.',
        'L’influence va dans les 2 sens. Les difficultés de l’enfant poussent aussi les parents à se durcir.',
        'Une autre méta-analyse réunit 428 études, dans plusieurs régions du monde.',
        'Elle trouve plus de ressemblances que de différences entre les cultures.',
        'Dans chaque région étudiée, les chercheurs relèvent un lien positif au moins. Il concerne les parents qui combinent chaleur et fermeté.',
        'Ce sont des corrélations, avec de petits effets.',
      ],
      sources: ['pinquart-2017', 'pinquart-kauser-2018'],
    },
    {
      id: 'techniques',
      titre: 'Les techniques qui vont avec de meilleurs effets',
      resume: 'Le compliment, et la conséquence logique.',
      lines: [
        'Une méta-analyse réunit 154 essais de programmes pour parents.',
        'En prévention, leurs effets sur les troubles du comportement restent faibles. En traitement, ils sont plus nets.',
        'Sur 26 techniques, trois vont avec de meilleurs effets.',
        'Le renforcement positif, notamment les compliments, et les conséquences naturelles ou logiques.',
        'Une conséquence logique est liée à l’acte : « Les chaussures restent au milieu ? Elles vont au placard jusqu’à demain. »',
        'Aucune technique ne va avec de meilleurs effets à long terme.',
      ],
      sources: ['leijten-2019'],
    },
    {
      id: 'frapper',
      titre: 'Jamais de tape',
      resume: 'La fessée va avec plus de risques pour l’enfant.',
      lines: [
        'Une méta-analyse réunit 111 résultats, sur plus de 160 000 enfants.',
        'Sur 17 effets moyens, 13 associent la fessée à davantage de risques. Ces risques concernent l’enfant.',
        'Ces effets ressemblent à ceux de la maltraitance physique.',
        'Ce sont des corrélations. Elles se retrouvent quel que soit le type d’étude.',
        'D’après des praticiens : trop en colère, faire une pause annoncée, puis revenir.',
        'Avant la pause, l’enfant doit être en sécurité.',
        '**Un enfant en danger**',
        'La sécurité d’un enfant ne se négocie pas.',
        'En France, le 119 répond aux enfants victimes de violence ou négligence. Les témoins peuvent aussi appeler.',
        'C’est gratuit, à toute heure. L’appel peut rester anonyme.',
        'En danger immédiat : le 17 ou le 112.',
      ],
      sources: ['gershoff-2016', 'solidarites-contacts'],
    },
    {
      id: 'trois-temps',
      titre: 'Chercher une solution à deux',
      resume: 'Aussi efficace que l’entraînement des parents, de 7 à 14 ans.',
      vitesse: 'complet',
      lines: [
        'Un essai par [[tirage-au-sort|tirage au sort]] réunit 134 jeunes. Ils ont entre 7 et 14 ans et présentent un trouble oppositionnel.',
        'Résoudre le problème à 2 donne des résultats comparables. L’entraînement classique des parents sert de comparaison.',
        'Après le traitement, environ la moitié n’avait plus le diagnostic. Aucun sur la liste d’attente.',
        'Un des auteurs a créé la méthode.',
        'Pour un désaccord ordinaire, sans trouble, c’est une extension.',
        'En pratique : « J’ai remarqué que le matin est tendu. Qu’est-ce qui est difficile pour toi ? Comment s’y prendre ? »',
      ],
      sources: ['ollendick-2016'],
    },
    {
      id: 'separation',
      titre: 'Après une séparation',
      resume: 'L’enfant reste hors du conflit.',
      vitesse: 'complet',
      lines: [
        'Une méta-analyse réunit 115 échantillons, près de 25 000 familles séparées.',
        'Le conflit entre parents va avec plus de difficultés chez l’enfant. Les effets sont petits.',
        'Ce lien passe en partie par les attitudes parentales. Les parents deviennent plus hostiles ou fixent moins de règles.',
        'Et par la confusion des rôles entre parent et enfant.',
        '« Ce sujet est entre ton père et moi. Ce n’est pas à toi de le régler. »',
      ],
      sources: ['van-dijk-2020'],
    },
    {
      id: 'cycle',
      titre: 'Les gestes du cycle, en famille',
      resume: 'Les mêmes gestes, avec ses proches.',
      lines: [
        'Repérer votre état avec la fiche consacrée au stress.',
        'Écouter et faire redire : voir la fiche « Écouter et vérifier ».',
        'Tenir une règle sans crier : voir la fiche « Tenir sous pression ».',
        'Après un emportement, revenir vers l’autre : voir la fiche « Débriefer et réparer ».',
      ],
      sources: [],
    },
  ],
  exemples: [
    {
      id: 'rangement',
      contexte: 'famille',
      titre: 'Le rangement du soir',
      situation: ['Jo rentre épuisé. La maison est en désordre.', 'Alix vient aussi de rentrer.'],
      maladroit: {
        lines: ['Jo : « Tu ne fais jamais rien dans cette maison. »', 'Alix : « Et toi, tu crois que tu fais tout ? »'],
        suite: ['La dispute monte.', 'Rien n’est rangé, et la soirée est gâchée.'],
      },
      reussi: {
        lines: [
          'Jo : « Je suis épuisé ce soir. J’aimerais partager le rangement avec toi. »',
          'Alix : « D’accord. Je fais la cuisine, tu fais le linge ? »',
        ],
        suite: ['Le partage est fait en cinq minutes.'],
      },
      debrief: [
        '« Jamais » et « rien » ont attaqué la personne : Alix s’est défendue.',
        'La personne décrit le fait, son ressenti et sa demande. L’autre peut alors répondre.',
        'La demande était précise : partager le rangement, ce soir.',
      ],
    },
    {
      id: 'ecrans',
      contexte: 'famille',
      titre: 'Les écrans du soir',
      situation: ['Mia, 8 ans, joue sur la tablette.', 'La règle de la maison : les écrans s’arrêtent à 19 h. Il est 19 h.'],
      maladroit: {
        lines: ['Alix menace Mia. « Arrête immédiatement ou je te prive de tout pendant 1 mois ! »'],
        suite: ['Mia hurle.', 'Alix cède au bout de dix minutes. La menace n’est pas tenue.'],
      },
      reussi: {
        lines: [
          'Alix : « Je comprends que tu aies envie de finir ta partie. Les écrans s’arrêtent à 19 h. »',
          '« Je reste avec toi pour ranger la tablette. »',
        ],
        suite: ['Mia râle, puis range.', 'Le lendemain, Alix la félicite : « Tu as arrêté à l’heure. Merci. »'],
      },
      debrief: [
        'Alix n’a pas tenu sa menace démesurée. Mia apprend ainsi que la règle peut céder.',
        'Reconnaître l’envie, puis tenir la règle : chaleur et cadre ensemble.',
        'Le compliment précis, le lendemain, a renforcé le bon geste.',
      ],
    },
    {
      id: 'matin',
      contexte: 'famille',
      titre: 'Le matin tendu',
      situation: ['Chaque matin, Mia, 8 ans, est en retard pour l’école.', 'Les cris se répètent.'],
      maladroit: {
        lines: ['Alix, en criant : « Tu le fais exprès ! Demain, tu te débrouilles ! »'],
        suite: ['Mia pleure dans la voiture.', 'Le lendemain, même retard.'],
      },
      reussi: {
        lines: [
          'Le soir, au calme : « J’ai remarqué que les matins sont tendus. »',
          '« Qu’est-ce qui est difficile pour toi, le matin ? »',
          'Mia : « Je cherche mes affaires partout. »',
          '« Comment s’y prendre, pour toi et pour moi ? » Mia propose de préparer son cartable la veille.',
        ],
        suite: ['Mia prépare son cartable le soir.', 'Les matins se calment en une semaine.'],
      },
      debrief: [
        'Crier sur le moment a ajouté de la tension.',
        'Le soir, au calme, la vraie difficulté est apparue.',
        'La solution venait de Mia : elle l’a tenue.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Avec le conjoint',
        faire: ['Un fait, un ressenti, une demande.', 'Une demande précise, pour maintenant.'],
        eviter: ['« Tu ne fais jamais rien. »', 'Ressortir tous les reproches passés.'],
      },
      {
        situation: 'Avec un enfant',
        faire: ['Une règle connue, tenue avec chaleur.', 'Un compliment précis.', 'Une conséquence logique, annoncée.'],
        eviter: ['Une menace qui ne sera pas tenue.', 'Le chantage affectif.', 'La tape, le cri, l’humiliation.'],
      },
      {
        situation: 'Entre adultes, devant l’enfant',
        faire: ['Régler le conflit hors de sa présence.'],
        eviter: ['Faire de l’enfant un messager.', 'Dénigrer l’autre parent.'],
      },
    ],
  },
  diapos,
};
