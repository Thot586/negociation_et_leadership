import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 9, négocier, avant : ce qui peut s'échanger, et le terrain commun.
 *
 * Sources ouvertes le 18 décembre 2026 (résumés) : Thompson (1991), 2 expériences ;
 * Murnighan, Babcock, Thompson et Pillutla (1999), 2 expériences ; Thompson et Hrebec (1996).
 * Leonardelli et coll. (2019), six expériences : résumé lu, recherche/01-negociation-science.md.
 * De Dreu et coll. (2000) : déjà vérifiée pour la fiche 5.
 * L'échange de sujets de priorités différentes n'est pas mesuré seul ici : noté D.
 */

const gestes: Geste[] = [
  {
    id: 'priorites',
    texte:
      'Classer vos sujets, du plus important au moins important. Puis demander ses priorités à l’autre. « Qu’est-ce qui compte le plus pour vous ? » Chercher ces informations mène à de meilleurs accords pour les deux.',
    court: 'Mes priorités, puis les siennes.',
    preuve: 'B',
    sources: ['thompson-1991'],
  },
  {
    id: 'echanger',
    texte:
      'Proposer ce qui compte peu pour vous et beaucoup pour l’autre. Demander en retour ce qui compte beaucoup pour vous.',
    court: 'Céder ce qui compte peu, contre ce qui compte beaucoup.',
    preuve: 'D',
    sources: ['fisher-ury-patton-2011', 'combalbert-mery-2019'],
  },
  {
    id: 'trois-offres',
    texte:
      'Proposer ensemble 2 ou 3 offres de même valeur pour vous. L’autre choisit. Son choix montre ce qui compte pour lui.',
    court: 'Deux ou trois offres de même valeur pour moi.',
    preuve: 'B',
    sources: ['leonardelli-2019'],
  },
  {
    id: 'ferme-souple',
    texte:
      'Vous soucier du résultat de l’autre, et tenir vos objectifs. Ensemble, ils mènent à de meilleurs accords pour les deux.',
    court: 'Souci de l’autre, objectifs tenus.',
    preuve: 'A',
    sources: ['de-dreu-2000'],
  },
  {
    id: 'reveler',
    texte:
      'Dire vos priorités, sans dire votre [[seuil]]. Sur un seul sujet, dévoiler ses préférences peut coûter cher.',
    court: 'Dire mes priorités, garder mon seuil.',
    preuve: 'C',
    sources: ['murnighan-1999', 'thompson-1991'],
    vitesse: 'complet',
  },
  {
    id: 'but-commun',
    texte:
      'Nommer un but commun. Un patient soigné, un projet qui aboutit, une maison plus calme. Il donne un cadre aux échanges.',
    court: 'Nommer un but commun.',
    preuve: 'D',
    sources: ['fisher-ury-patton-2011', 'combalbert-mery-2019'],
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
    titre: 'Ce qui peut s’échanger, et le terrain commun',
    puces: ['Négocier, avant la rencontre.'],
    notes:
      'Une négociation compte souvent plusieurs sujets. Ils ne comptent pas autant pour chacun. C’est là que se trouvent les échanges utiles aux deux.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Agrandir avant de partager',
    puces: ['Chacun a ses priorités.', 'Échanger ce qui compte peu contre ce qui compte beaucoup.'],
    etapes: 2,
    notes:
      'Beaucoup de personnes croient que l’autre veut l’inverse sur tout. Souvent, c’est faux. Un sujet compte beaucoup pour l’un et peu pour l’autre. En échangeant, les deux gagnent.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Avant d’entrer',
    puces: [puce('priorites'), puce('echanger'), puce('trois-offres'), puce('ferme-souple')],
    etapes: 4,
    notes:
      'Premier geste : classer vos sujets, puis demander ceux de l’autre. Dans 2 expériences, chercher ces informations améliore l’accord pour les 2 parties. Deuxièmement, céder sur un point secondaire pour obtenir votre priorité. Troisième : proposer deux ou trois offres de même valeur pour vous. Six expériences appuient ce geste. Quatrième : vous soucier du résultat de l’autre, et tenir vos objectifs. Une méta-analyse le soutient.',
  },
  {
    id: 'trois-offres',
    gabarit: 'schema',
    titre: 'Trois offres, un choix qui renseigne',
    media: { type: 'illustration', ref: 'trois-offres' },
    notes:
      'Cas fictif. Une jeune entreprise propose trois offres à un premier client. Les trois ont la même valeur pour elle. Le client accepte un délai plus long pour payer moins. Il tient au prix, moins au délai. La suite de la discussion peut porter sur le délai.',
  },
  {
    id: 'complet',
    gabarit: 'liste',
    titre: 'Pour un accord important',
    puces: [puce('reveler'), puce('but-commun')],
    etapes: 2,
    notes:
      'Dire vos priorités aide à trouver des échanges. Votre seuil, gardez-le pour vous. Dans 2 expériences, le marchandage porte sur un seul sujet. Dévoiler ses préférences coûte alors cher. Des praticiens conseillent de nommer un but commun pour guider les échanges.',
  },
  {
    id: 'cas',
    gabarit: 'cas',
    titre: 'Les gardes de janvier',
    puces: [
      'Inès et Malo veulent moins de gardes.',
      'Tout partager en deux : aucune n’est contente.',
      'Classer : Inès tient à ses week-ends, Malo à ses mardis.',
      'Échange : chacun garde ce qui compte pour lui.',
    ],
    etapes: 4,
    notes:
      'Cas fictif. Deux soignants, Inès et Malo, négocient leurs gardes de janvier. Première version : ils coupent tout en deux, et personne n’est satisfait. Seconde version : ils classent leurs priorités. Inès tient aux week-ends, pour la garde de ses enfants. Malo tient aux mardis, pour sa formation. Ils échangent, et chacun obtient ce qui compte pour lui.',
  },
  {
    id: 'video-offres',
    gabarit: 'video',
    titre: 'Trois offres de même valeur, pas à pas',
    media: { type: 'video', ref: 'premier-client' },
    notes:
      'La vidéo dure moins de deux minutes, sans son. Sam baisse son prix sans contrepartie. Le client demande encore plus. Puis quatre étapes. Classer ses priorités. Préparer trois offres de même valeur. Laisser choisir le client. Il privilégie le prix au délai. Demander en retour ce qui compte : une référence. Cas fictif.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'À faire, à éviter',
    colonnes: ['À faire', 'À éviter'],
    puces: [
      'Classer mes sujets.',
      'Demander ce qui compte pour l’autre.',
      'Échanger, jamais céder seul.',
      'Couper chaque sujet en deux.',
      'Croire qu’il veut l’inverse sur tout.',
      'Révéler mon seuil.',
    ],
    notes:
      'À faire : classer vos sujets du plus important au moins important. Demander ce qui compte pour l’autre. Céder seulement en échange. À éviter : couper chaque sujet en deux, par réflexe. Croire que l’autre veut l’inverse sur tout. Révéler votre seuil.',
  },
];

export const ficheEchanger: Fiche = {
  id: 'ce-qui-peut-s-echanger',
  titre: 'Ce qui peut s’échanger, et le terrain commun',
  court: 'Échanger',
  volet: 'negociation',
  phase: 'avant',
  essentiel: {
    idee: ['Chaque sujet ne compte pas autant pour chacun.', 'Échanger ce qui compte peu pour vous contre ce qui compte beaucoup.'],
    gestes,
  },
  illustration: {
    id: 'trois-offres',
    src: 'art/trois-offres.svg',
    alt: 'Cas fictif. Une jeune entreprise propose 3 offres à son premier client. Toutes ont la même valeur pour elle. Offre A : 12 000 euros, livraison en 2 mois, assistance 6 mois. Offre B : 10 000 euros, livraison en 4 mois, assistance 6 mois. Offre C : 14 000 euros, livraison en 2 mois, assistance 12 mois. Le client choisit B. Il tient au prix, moins au délai.',
    legende: 'Cas fictif. Leonardelli et coll., 2019, six expériences.',
    conclusion: 'Le choix de l’autre montre ses priorités.',
  },
  histoire: {
    munich: 'Les ravisseurs réclament plus de 200 prisonniers, puis un avion. Leurs chefs attendent aussi un succès de propagande.',
    cuba: 'Publiquement, le retrait des missiles répond à une promesse. Les États-Unis s’engagent à ne pas envahir Cuba.',
    sources: ['bpb-2022', 'riegler-2022', 'frus-1962-d96'],
  },
  video: {
    id: 'premier-client',
    src: 'videos/trois-offres.mp4',
    poster: 'videos/trois-offres.jpg',
    portrait: { src: 'videos/trois-offres-portrait.mp4', poster: 'videos/trois-offres-portrait.jpg' },
    title: 'Le premier client : trois offres de même valeur',
    // Repères recalés sur tools/art/videos/trois_offres.py (début de chaque scène, en secondes).
    steps: [
      {
        t: 6,
        label: 'Avant',
        title: 'Avant : céder sans rien demander',
        lines: [
          'Le premier client de Sam, une clinique, trouve le prix trop élevé.',
          'Sam baisse le prix de 20 %, sans rien demander. Le client demande alors une livraison plus rapide. Sam accepte encore.',
          'Le contrat ne couvre plus les coûts.',
        ],
      },
      {
        t: 27.1,
        label: 'Priorités',
        title: 'Étape 1 : classer ses priorités',
        lines: ['Avant le rendez-vous, Sam classe ses priorités. Couvrir les coûts vient en premier, puis obtenir une référence. Le délai compte peu.'],
      },
      {
        t: 41.5,
        label: 'Trois offres',
        title: 'Étape 2 : préparer trois offres de même valeur',
        lines: ['A : 12 000 euros, livré en 2 mois. B : 10 000 euros, livré en 4 mois. C : 14 000 euros, avec un an d’assistance. Toutes couvrent les coûts.'],
      },
      {
        t: 57.8,
        label: 'Son choix',
        title: 'Étape 3 : laisser l’autre choisir',
        lines: ['Sam : « Voici trois offres. Laquelle vous convient ? » Le client choisit B : le prix compte plus que le délai.'],
      },
      {
        t: 77.5,
        label: 'Échanger',
        title: 'Étape 4 : demander en retour ce qui compte',
        lines: ['Sam : « Avec B, est-il possible de citer votre clinique comme référence ? » Le client accepte.'],
      },
      {
        t: 97.5,
        label: 'Après',
        title: 'Après : un contrat qui couvre les coûts',
        lines: [
          'Le contrat couvre les coûts. Sam obtient une référence utile pour les clients suivants.',
          'Classer ses priorités : des expériences, niveau B. Trois offres de même valeur : six expériences, niveau B. Les praticiens conseillent une concession secondaire en échange d’une priorité. Niveau D.',
          'Cas fictif.',
        ],
      },
    ],
  },
  essai: {
    quand: 'Avant une discussion avec plusieurs sujets à régler.',
    etapes: [
      'Classer ses sujets : ce qui compte beaucoup, ce qui compte peu.',
      'Préparer deux ou trois offres de même valeur pour soi.',
      'Pendant l’échange, demander à l’autre ses priorités.',
    ],
    bilan: 'Qu’avez-vous cédé, et contre quoi ?',
  },
  lecture: [
    {
      id: 'priorites',
      titre: 'Tous les sujets ne comptent pas autant',
      resume: 'Classer les siens, découvrir ceux de l’autre, puis échanger.',
      lines: [
        'Une négociation porte souvent sur plusieurs sujets.',
        'Un salaire, une date de début, des jours de télétravail.',
        'Pour vous, le télétravail compte beaucoup, la date peu.',
        'Pour l’autre, c’est peut-être l’inverse.',
        'Céder la date contre le télétravail fait gagner les deux.',
        '**Ce que montrent les études**',
        'Beaucoup de personnes pensent que l’autre veut l’inverse sur tout.',
        'Une méta-analyse de 32 expériences révèle des points communs souvent inaperçus.',
        'Deux expériences comparent ces stratégies. Chercher les priorités de l’autre ou indiquer les siennes.',
        'Les accords deviennent meilleurs pour les deux.',
        'Il suffit qu’une seule des deux personnes le fasse.',
      ],
      sources: ['thompson-1991', 'thompson-hrebec-1996'],
    },
    {
      id: 'trois-offres',
      titre: 'Deux ou trois offres en même temps',
      resume: 'Même valeur pour vous, un choix qui renseigne.',
      lines: [
        'Préparer 2 ou 3 offres de valeur vraiment égale pour vous.',
        'Elles diffèrent sur les sujets.',
        'Plus cher et plus rapide, ou moins cher et plus lent.',
        'Présentez-les ensemble, et laissez l’autre choisir.',
        'Son choix montre ce qui compte pour lui.',
        '**Ce que montrent les études**',
        'Six expériences ont testé ces offres multiples, en laboratoire.',
        'Elles fixent un repère plus fort qu’une offre seule.',
        'L’autre les trouve plus sincères.',
        'Il y trouve plus souvent une option qui lui plaît.',
        'Celui qui les propose passe pour plus coopératif.',
      ],
      sources: ['leonardelli-2019'],
    },
    {
      id: 'reveler',
      titre: 'Dire ses priorités, garder son seuil',
      resume: 'Dire ce qui compte aide. Dire son minimum coûte.',
      vitesse: 'complet',
      lines: [
        'Dire vos priorités aide l’autre à proposer des échanges utiles.',
        'Votre seuil, lui, reste pour vous.',
        'L’autre pourrait viser juste au-dessus.',
        'Deux expériences montrent un risque.',
        'Sur un seul sujet, comme un prix, révéler ses préférences coûte.',
        'Les négociateurs expérimentés y obtiennent nettement plus que les novices.',
        'Avec plusieurs sujets, partager l’information aide davantage les deux.',
        'En pratique : dire vos priorités pas à pas.',
        'Vérifier que l’autre partage aussi les siennes.',
      ],
      sources: ['murnighan-1999', 'thompson-1991'],
    },
    {
      id: 'terrain-commun',
      titre: 'Le terrain commun',
      resume: 'Un but partagé, nommé au début.',
      vitesse: 'complet',
      lines: [
        'Les deux parties partagent souvent un but plus large.',
        'Un patient bien soigné. Un projet de recherche publié. Une famille plus calme.',
        'Le nommer au début donne un cadre aux échanges.',
        '« Ce projet, vous et moi voulons qu’il aboutisse. »',
        'Ce conseil vient de [[praticien|praticiens]] : Fisher, Ury et Patton, Combalbert et Mery. Il n’a pas été mesuré seul.',
      ],
      sources: ['fisher-ury-patton-2011', 'combalbert-mery-2019'],
    },
  ],
  exemples: [
    {
      id: 'gardes',
      contexte: 'equipe-soignante',
      titre: 'Les gardes de janvier',
      situation: [
        'Inès et Malo travaillent comme infirmiers dans le même service. Ils se répartissent les gardes de janvier.',
        'Chacun voudrait en faire moins.',
        'La cadre leur demande de s’entendre.',
      ],
      maladroit: {
        lines: [
          'Inès : « Coupons en deux, c’est le plus juste. »',
          'Ils partagent chaque semaine moitié, moitié.',
        ],
        suite: ['Inès travaille deux week-ends sur quatre, sans voir ses enfants.', 'Malo rate deux mardis de formation.'],
      },
      reussi: {
        lines: [
          'Inès : « Qu’est-ce qui compte le plus pour toi, en janvier ? »',
          'Malo : « Mes mardis : j’ai une formation. Le reste m’est égal. »',
          'Inès : « Pour moi, ce sont les week-ends : j’ai mes enfants. »',
          'Ils échangent : Inès prend les mardis, Malo les week-ends.',
        ],
        suite: ['Chacun garde ce qui compte pour lui.', 'La cadre valide en deux minutes.'],
      },
      debrief: [
        'Couper en deux semblait juste, mais laissait les deux perdants.',
        'Une question a révélé des priorités différentes.',
        'L’échange a créé un accord meilleur pour les deux.',
      ],
    },
    {
      id: 'client',
      contexte: 'startup',
      titre: 'Le premier client',
      situation: [
        'Sam vend un logiciel à un premier client, une clinique.',
        'Le client trouve le prix trop élevé.',
        'Le prix, le délai de livraison et l’assistance sont à discuter.',
      ],
      maladroit: {
        lines: ['Sam baisse le prix de 20 %, sans rien demander.', 'Le client demande alors une livraison plus rapide.'],
        suite: ['Sam accepte encore.', 'Le contrat ne couvre plus les coûts.'],
      },
      reussi: {
        lines: [
          'Sam prépare trois offres de même valeur pour l’entreprise.',
          'A : 12 000 euros, livré en 2 mois. B : 10 000 euros, livré en 4 mois. C : 14 000 euros, avec un an d’assistance.',
          'Le client choisit B : le prix compte plus que le délai.',
          'Sam : « Avec B, est-il possible de citer votre clinique comme référence ? »',
          'Le client accepte.',
        ],
        suite: ['Le contrat couvre les coûts.', 'Sam obtient une référence utile pour les clients suivants.'],
      },
      debrief: [
        'Céder sans échange a appelé d’autres demandes.',
        'Le choix entre trois offres a montré la priorité du client.',
        'La référence comptait peu pour le client et beaucoup pour Sam.',
      ],
    },
    {
      id: 'donnees',
      contexte: 'recherche',
      titre: 'Les données partagées',
      situation: [
        'Ana et une équipe partenaire ont recueilli des données ensemble.',
        'Les deux équipes veulent publier vite.',
        'La discussion porte sur qui publie en premier.',
      ],
      maladroit: {
        lines: [
          'Ana : « Mon équipe a fait le plus gros du travail. Elle publie d’abord. »',
          'Le partenaire refuse. Le désaccord dure des mois.',
        ],
        suite: ['Personne ne publie.', 'Une autre équipe publie un résultat proche.'],
      },
      reussi: {
        lines: [
          'Ana : « Qu’est-ce qui compte le plus pour vous ? »',
          'Le partenaire : « Un article avant la fin de l’année, pour un financement. »',
          'Pour Ana, l’essentiel est d’utiliser les données dans une thèse.',
          'Le partenaire publie d’abord. L’équipe d’Ana utilise les données pour sa thèse, sans attendre.',
        ],
        suite: ['Le partenaire obtient son financement.', 'La thèse avance.'],
      },
      debrief: [
        'Chacun croyait vouloir la même chose : être premier.',
        'Les priorités étaient différentes : un délai pour l’un, un usage pour l’autre.',
        'Le but commun, publier ces données, a rendu l’échange facile.',
      ],
    },
  ],
  faireEviter: {
    lignes: [
      {
        situation: 'Avant la rencontre',
        faire: ['Classer vos sujets du plus important au moins important.', 'Préparer deux ou trois offres de même valeur pour vous.'],
        eviter: ['Préparer une seule offre, à prendre ou à laisser.'],
      },
      {
        situation: 'Pendant',
        faire: ['Demander ce qui compte le plus pour l’autre.', 'Céder seulement en échange.'],
        eviter: ['Couper chaque sujet en deux, par réflexe.', 'Céder seul, en espérant un geste en retour.'],
      },
      {
        situation: 'Sur l’information',
        faire: ['Dire vos priorités pas à pas.'],
        eviter: ['Révéler votre seuil.', 'Tout dire sans que l’autre partage rien.'],
      },
    ],
  },
  diapos,
};
