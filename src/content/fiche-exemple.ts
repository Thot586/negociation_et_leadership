import type { Fiche, Source, Terme } from './types';

/**
 * Fiche fictive pour tester l'affichage du socle.
 * Elle sera remplacée par les vraies fiches : supprimer ce fichier et retirer ses 3 exports de `index.ts`.
 */
export const termesExemple: Terme[] = [
  {
    id: 'ecoute-active',
    mot: 'Écoute active',
    definition: ['Écouter sans préparer sa réponse.', 'Puis redire ce que vous avez compris, pour le vérifier.'],
  },
];

export const sourcesExemple: Source[] = [
  {
    id: 'source-fictive',
    texte: 'Auteur fictif (2020). Titre fictif pour tester l’affichage. Revue fictive, 1(1), 1-10.',
    type: 'article',
    niveau: 'C',
  },
];

export const ficheExemple: Fiche = {
  id: 'exemple-ecouter-et-verifier',
  titre: 'Écouter et vérifier ce que l’autre veut dire',
  court: 'Écouter et vérifier',
  volet: 'negociation',
  phase: 'pendant',
  essentiel: {
    idee: ['Redire ce que vous avez compris évite des malentendus.', 'La personne corrige tout de suite si besoin.'],
    gestes: [
      {
        id: 'redire',
        texte: 'Redire avec vos mots ce que l’autre vient de dire. C’est de l’[[ecoute-active]].',
        court: 'Redire avec ses mots',
        preuve: 'C',
        sources: ['source-fictive'],
      },
      {
        id: 'demander',
        texte: 'Demander « Ai-je bien compris ? » avant de répondre.',
        court: 'Demander « Ai-je bien compris ? »',
        preuve: 'D',
        sources: [],
      },
    ],
  },
  lecture: [
    {
      id: 'pourquoi',
      titre: 'Pourquoi vérifier',
      resume: 'Un malentendu coûte plus cher qu’une question.',
      lines: [
        'Chacun entend avec sa propre situation en tête.',
        'Une phrase peut donc avoir deux sens.',
        'Vérifier prend 10 secondes.',
      ],
    },
    {
      id: 'comment',
      titre: 'Comment faire',
      resume: 'Trois gestes courts.',
      lines: ['**Redire** l’idée principale.', '**Nommer** ce que la personne semble ressentir.', '**Demander** si c’est juste.'],
    },
  ],
  exemples: [
    {
      id: 'planning',
      contexte: 'equipe-soignante',
      titre: 'Changer un planning de garde',
      situation: ['Une infirmière demande à échanger sa garde.', 'Le cadre ne sait pas pourquoi.'],
      maladroit: {
        lines: ['Le cadre répond tout de suite : « Impossible, le planning est bouclé. »'],
        suite: ['L’infirmière se tait.', 'Elle ne parle pas de son problème de garde d’enfant.'],
      },
      reussi: {
        lines: ['Le cadre dit : « Vous voulez échanger parce que la garde tombe mal. Ai-je bien compris ? »'],
        suite: ['L’infirmière explique sa contrainte.', 'Ils trouvent un autre créneau ensemble.'],
      },
      debrief: ['La question a ouvert la vraie raison.', 'Le refus immédiat l’avait fermée.'],
    },
    {
      id: 'repas',
      contexte: 'famille',
      titre: 'Choisir où partir en vacances',
      situation: ['Deux parents hésitent entre la mer et la montagne.'],
      maladroit: {
        lines: ['L’un dit : « La montagne, c’est trop fatigant. »'],
        suite: ['L’autre se braque.'],
      },
      reussi: {
        lines: ['L’un dit : « Tu veux plus de calme, c’est ça ? »'],
        suite: ['L’autre précise qu’il veut surtout marcher.', 'Ils choisissent une petite randonnée au bord de la mer.'],
      },
      debrief: ['Redire a fait apparaître le besoin derrière le choix.'],
    },
  ],
  faireEviter: {
    titre: 'Faire et éviter',
    lignes: [
      {
        situation: 'Quand l’autre parle longtemps',
        faire: ['Attendre la fin.', 'Redire l’essentiel.'],
        eviter: ['Couper pour répondre.', 'Préparer sa réplique pendant ce temps.'],
      },
      {
        situation: 'Quand l’autre est en colère',
        faire: ['Nommer la colère calmement.'],
        eviter: ['Dire « Calmez-vous ».'],
      },
    ],
  },
  tableaux: [
    {
      id: 'reformuler',
      titre: 'Trois façons de vérifier',
      coin: 'Façon',
      colonnes: ['Ce que vous dites', 'Quand l’utiliser'],
      lignes: [
        { intitule: 'Redire', cellules: [['« Vous voulez changer de garde. »'], ['Quand la demande est claire.']] },
        { intitule: 'Nommer', cellules: [['« Cela semble vous peser. »'], ['Quand l’émotion est visible.']] },
        { intitule: 'Demander', cellules: [['« Ai-je bien compris ? »'], ['Avant de répondre.']] },
      ],
    },
  ],
  diapos: [
    {
      id: 'titre',
      gabarit: 'titre',
      titre: 'Écouter et vérifier',
      notes: 'Cette fiche décrit comment vérifier sa compréhension avant de répondre.',
    },
    {
      id: 'gestes',
      gabarit: 'liste',
      titre: 'Trois gestes',
      puces: ['Redire', 'Nommer', 'Demander'],
      etapes: 3,
      notes: 'Redire l’idée, nommer le ressenti, puis demander si c’est juste. Chaque geste prend quelques secondes.',
    },
  ],
};
