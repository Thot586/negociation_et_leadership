/**
 * Fiches d'essai pour vérifier les gabarits de diapositives pendant le développement.
 * Ce fichier n'entre pas dans la version publiée : `deck.ts` ne le lit qu'avec `import.meta.env.DEV`.
 */
import type { Fiche } from '../content/types';

const poster = '';

const base = {
  essentiel: { idee: ['Fiche d’essai.'], gestes: [] },
  lecture: [],
  exemples: [],
};

export const demoFiches: Fiche[] = [
  {
    ...base,
    id: 'demo-gabarits',
    titre: 'Essai : tous les gabarits',
    court: 'Essai des gabarits',
    volet: 'socle',
    phase: 'socle',
    illustration: {
      id: 'boucle',
      src: 'scenes/redire.webp',
      alt: 'Deux collègues parlent, assis à une petite table.',
      echange: [
        { geste: 'Sacha raconte', mots: '« Les plannings changent tout le temps. »' },
        { geste: 'Camille redit, puis demande', mots: '« Les changements de dernière minute vous épuisent ? »' },
      ],
      legende: 'Écouter, redire avec ses mots, vérifier.',
      conclusion: 'L’autre se sent compris.',
    },
    video: {
      id: 'redire',
      src: 'demo/absente.mp4',
      poster,
      title: 'Redire en 3 étapes',
      steps: [{ t: 0, label: 'Écouter', title: 'Écouter', lines: ['Laisser finir.'] }],
    },
    diapos: [
      { id: 'titre', gabarit: 'titre', titre: 'Écouter et vérifier ce que l’autre veut dire', puces: ['Un geste court qui évite des malentendus'], notes: 'Titre de la fiche d’essai.' },
      { id: 'idee', gabarit: 'idee', titre: 'L’idée', puces: ['Redire évite un malentendu.', 'La personne corrige tout de suite', 'Dix secondes suffisent'], etapes: 3, notes: 'Une idée, puis ce qui la soutient.' },
      { id: 'liste', gabarit: 'liste', titre: 'Trois gestes', puces: ['Redire l’idée principale', 'Nommer ce que la personne ressent', 'Demander si c’est juste', 'Attendre la réponse'], etapes: 4, notes: 'Chaque geste prend quelques secondes.' },
      {
        id: 'compare',
        gabarit: 'compare',
        titre: 'Deux réponses au même message',
        puces: ['« Impossible, le planning est bouclé. »', 'L’infirmière se tait', '« Vous voulez échanger parce que la garde tombe mal. »', 'Elle explique sa contrainte'],
        colonnes: ['Version maladroite', 'Version réussie'],
        etapes: 4,
        notes: 'Même situation, deux débuts de réponse.',
      },
      { id: 'schema', gabarit: 'schema', titre: 'La boucle d’écoute', media: { type: 'illustration', ref: 'boucle' }, notes: 'Le dessin se comprend seul.' },
      { id: 'video', gabarit: 'video', titre: 'Redire en pratique', media: { type: 'video', ref: 'redire' }, notes: 'La vidéo montre le geste.' },
      { id: 'cas', gabarit: 'cas', titre: 'Changer un planning de garde', puces: ['Une infirmière demande un échange de garde', 'Le cadre répond tout de suite : « Impossible »', 'Elle ne parle pas de sa garde d’enfant', 'Il demande : « Ai-je bien compris ? »', 'Ils trouvent un autre créneau'], etapes: 5, notes: 'Cas fictif.' },
    ],
  },
  {
    ...base,
    id: 'demo-pendant',
    titre: 'Essai : seconde fiche',
    court: 'Seconde fiche',
    volet: 'negociation',
    phase: 'pendant',
    diapos: [
      { id: 'titre', gabarit: 'titre', titre: 'Seconde fiche', notes: 'Pour voir le plan général entre deux fiches.' },
      { id: 'liste', gabarit: 'liste', titre: 'Une liste longue pour éprouver la mise en page', puces: ['Première puce longue, qui passe à la ligne sur téléphone', 'Deuxième puce', 'Troisième puce', 'Quatrième puce', 'Cinquième puce', 'Sixième puce'], notes: 'Essai de débordement.' },
    ],
  },
  {
    ...base,
    id: 'demo-diriger',
    titre: 'Essai : troisième fiche',
    court: 'Troisième fiche',
    volet: 'leadership',
    phase: 'leadership',
    diapos: [{ id: 'titre', gabarit: 'titre', titre: 'Troisième fiche', notes: 'Fin de la séance d’essai.' }],
  },
];
