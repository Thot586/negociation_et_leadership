import type { Diapo, Fiche, Geste } from '../types';

/**
 * Fiche 23, cas d'école : Munich 1972 et Cuba 1962, côte à côte.
 *
 * Munich : Aus Politik und Zeitgeschichte 36/2022 (Oberloskamp, Riegler), page de la bpb et communiqué du gouvernement
 * fédéral lus le 18 décembre 2026, Time (2002). Les faits qui ne reposent que sur Wikipédia ne sont pas repris
 * (nombre de ravisseurs compté, noms). Les chiffres qui divergent ne sont pas donnés. Relu après la relecture du 18 décembre :
 * aucun jugement sur une intention (« niés », « pas analysé ») que les sources ne donnent pas.
 * Cuba : mémorandum de Robert Kennedy (FRUS, document 96), lu le 18 décembre 2026 ; Welch et Blight (1987),
 * Hershberg (1995), Sherwin (2012), White (2007), lus pendant la recherche (recherche/05).
 * Un cas historique illustre, il ne prouve pas : c'est écrit sur la page. Ton sobre, aucune cause jugée.
 * Relecture scientifique du 25 décembre 2026 : réponse à la seconde lettre (FRUS, document 95), débat du 27 octobre.
 */

const gestes: Geste[] = [
  {
    id: 'roles',
    texte:
      'Séparer celui qui parle et celui qui décide. À Munich, les mêmes responsables parlaient au chef du [[commando]] et décidaient. Certains se sont offerts comme otages.',
    court: 'Celui qui parle ne décide pas seul.',
    preuve: 'D',
    sources: ['wolff-2002', 'oberloskamp-2022'],
  },
  {
    id: 'but',
    texte:
      'Chercher ce que l’autre veut au-delà de sa demande. Le commando réclamait des prisonniers et un avion. Ses chefs espéraient aussi profiter de la diffusion des Jeux en direct. Ils visaient un succès de propagande.',
    court: 'Au-delà de la demande, le but.',
    preuve: 'D',
    sources: ['riegler-2022'],
  },
  {
    id: 'groupe',
    texte:
      'Faire délibérer un groupe, avec plusieurs options. Le 16 octobre, Kennedy réunit son comité. Les discussions portent surtout sur une frappe contre Cuba. Le 27, d’après deux chercheurs, la frappe y trouvait peu de soutien.',
    court: 'Un groupe, plusieurs options.',
    preuve: 'D',
    sources: ['welch-blight-1987'],
  },
  {
    id: 'sortie',
    texte:
      'Laisser à l’autre une issue qu’il peut accepter. À Cuba, le retrait des missiles a une contrepartie. Les États-Unis promettent de ne pas envahir l’île.',
    court: 'Une issue que l’autre peut accepter.',
    preuve: 'D',
    sources: ['frus-1962-d96', 'state-historian-cuba'],
  },
  {
    id: 'apres',
    texte:
      'Après un drame, ouvrir les dossiers sans attendre. En 2022, la ministre de l’Intérieur reconnaît les retards concernant Munich. Des questions sont restées trop longtemps sans réponse. Le président demande pardon.',
    court: 'Après : ouvrir les dossiers, réparer.',
    preuve: 'D',
    sources: ['bundesregierung-2022'],
  },
];

const parId = Object.fromEntries(gestes.map((g) => [g.id, g]));

/** Puce de diapositive tirée du geste : rien n'est écrit deux fois. */
const puce = (id: string) => `${parId[id].court} Preuve ${parId[id].preuve}.`;

const diapos: Diapo[] = [
  {
    id: 'titre',
    gabarit: 'titre',
    titre: 'Munich 1972 et Cuba 1962',
    puces: ['Deux crises, côte à côte.'],
    notes:
      'Deux crises. Dans une crise, 11 membres de l’équipe d’Israël et un policier meurent. L’autre s’arrête au bord de la guerre. Elles posent les questions du cycle. Un cas historique illustre : il ne prouve pas.',
  },
  {
    id: 'idee',
    gabarit: 'idee',
    titre: 'Les mêmes questions, deux histoires',
    puces: ['Munich : un manque relevé à chaque étape.', 'Cuba : une issue, avec de la chance et un secret.'],
    etapes: 2,
    notes:
      'À Munich, en septembre 1972, 11 membres de l’équipe olympique d’Israël meurent. Un policier est aussi tué. Les historiens relèvent un manque à chaque étape : préparation, rôles, plan, suites. La crise de Cuba dure du 16 au 28 octobre 1962. Les États-Unis et l’Union soviétique trouvent une issue. La chance a joué, et une partie de l’accord est restée secrète. Ces histoires sont documentées. Elles ne prouvent aucune méthode.',
  },
  {
    id: 'gestes',
    gabarit: 'liste',
    titre: 'Cinq leçons',
    puces: [puce('roles'), puce('but'), puce('groupe'), puce('sortie'), puce('apres')],
    etapes: 5,
    notes:
      'Première leçon : celui qui parle ne décide pas seul. Deuxième : au-delà de la demande, chercher le but. Troisième : faire délibérer un groupe, avec plusieurs options. Quatrième : laisser à l’autre une issue qu’il peut accepter. Cinquième : après un drame, ouvrir les dossiers et réparer. Ces leçons sont des avis. Elles rejoignent des résultats de recherche présentés dans les autres fiches.',
  },
  {
    id: 'tableau',
    gabarit: 'schema',
    titre: 'Point par point',
    media: { type: 'illustration', ref: 'munich-cuba' },
    notes:
      'Les mêmes cinq questions, posées aux deux crises. À Munich, les mêmes responsables parlent et décident. Le commando veut des prisonniers, et ses chefs un succès de propagande. Il n’y a ni plan de crise ni négociateur formé. Le départ promis est une ruse, sans les moyens de la mener. Des questions sont restées trop longtemps sans réponse. À Cuba, un comité délibère, un messager porte un message discret. La réponse porte surtout sur la lettre la plus acceptable. Le mot quarantaine remplace le mot blocus. Une ligne directe suit la crise.',
  },
  {
    id: 'reserves',
    gabarit: 'liste',
    titre: 'Les réserves',
    puces: ['Cuba : de la chance.', 'Cuba : une assurance secrète, niée des années.', 'Munich : une commission d’historiens, en 2022.'],
    etapes: 3,
    notes:
      'La chance a aussi joué à Cuba. Un sous-marin soviétique a failli tirer une torpille nucléaire. La promesse concernant la Turquie est longtemps restée secrète. Les responsables ont nié son existence pendant des années. Cet exemple ne constitue pas un modèle. Pour Munich, une commission d’historiens a été annoncée en 2022. Les leçons tirées de ces cas sont des avis, pas des preuves.',
  },
  {
    id: 'faire-eviter',
    gabarit: 'compare',
    titre: 'Ce que relèvent les historiens',
    colonnes: ['Cuba, octobre 1962', 'Munich, septembre 1972'],
    puces: [
      'Un comité, plusieurs options.',
      'Un messager, un canal discret.',
      'Une issue acceptable pour l’autre.',
      'Les mêmes personnes parlent et décident.',
      'Ni plan de crise, ni négociateur formé.',
      'Des questions restées trop longtemps sans réponse.',
    ],
    notes:
      'À Cuba, des historiens relèvent un comité qui délibère, avec plusieurs options. Un messager porte un message par un canal discret. L’issue est acceptable pour l’autre. À Munich, ils relèvent que les mêmes personnes parlent et décident. Il n’y a ni plan de crise, ni négociateur formé. En 2022, la ministre reconnaît des questions restées trop longtemps sans réponse.',
  },
];

export const ficheMunichCuba: Fiche = {
  id: 'munich-et-cuba',
  titre: 'Munich 1972 et Cuba 1962, côte à côte',
  court: 'Munich et Cuba',
  volet: 'pratique',
  phase: 'cas',
  essentiel: {
    idee: ['Deux crises soulèvent les mêmes questions. Qui décide ? Que veut l’autre ? Quelle issue lui laisser ?', 'Un cas historique illustre. Il ne prouve pas.'],
    gestes,
  },
  illustration: {
    id: 'munich-cuba',
    titre: 'Munich 1972 et Cuba 1962, point par point',
    contexte: 'Deux crises, les mêmes questions. Un cas historique illustre : il ne prouve pas.',
    tableau: {
      coin: 'Question',
      colonnes: ['Munich, septembre 1972', 'Cuba, octobre 1962'],
      lignes: [
        {
          intitule: 'Qui parle, qui décide ?',
          cellules: [['Les mêmes responsables parlent et décident.', 'Certains s’offrent en otages.'], ['Un comité délibère.', 'Robert Kennedy, frère du président, porte un message discret.']],
        },
        {
          intitule: 'Que veut l’autre ?',
          cellules: [['Des prisonniers, un avion.', 'Et pour ses chefs, un succès de propagande.'], ['Deux lettres de Khrouchtchev.', 'La réponse porte surtout sur la première.', 'La seconde ajoutait la Turquie.']],
        },
        {
          intitule: 'Sans accord, quel plan ?',
          cellules: [['Ni plan de crise, ni négociateur formé.', 'Des forces mal préparées.'], ['Une « quarantaine » navale.', 'Le mot blocus supposait la guerre.']],
        },
        {
          intitule: 'Quelle issue ?',
          cellules: [['Un départ promis : une ruse, sans les moyens de la mener.'], ['Le retrait des missiles, contre la promesse de ne pas envahir l’île.', 'Et une assurance orale sur la Turquie, tenue secrète.']],
        },
        {
          intitule: 'Et après ?',
          cellules: [['Des questions restées trop longtemps sans réponse.', 'En 2022, le président allemand demande pardon.'], ['Une ligne directe entre Washington et Moscou.']],
        },
      ],
    },
    repere: 'À Cuba, la chance compte aussi. Un secret demeure pendant des années.',
    legende: 'Oberloskamp, Riegler, 2022. Gouvernement fédéral allemand, 2022. Welch et Blight, 1987. Kennedy, 1962. Hershberg, 1995. Département d’État.',
    conclusion: 'Ces deux cas posent les questions du cycle. Ils illustrent, sans prouver.',
  },
  lecture: [
    {
      id: 'munich',
      titre: 'Munich, 5 et 6 septembre 1972',
      resume: 'Une prise d’otages, un jour et une nuit.',
      lines: [
        'Le 5 septembre, vers 4 h, 8 membres de [[septembre-noir|Septembre noir]] arrivent. Ils entrent dans le village olympique.',
        'Deux membres de l’équipe d’Israël sont tués. Neuf sont pris en otages.',
        'Les ravisseurs exigent la libération de plus de 200 prisonniers. Ils réclament ensuite un avion pour Le Caire.',
        'Les échéances sont repoussées plusieurs fois.',
        'Les 9 otages sont tués à la base aérienne de Fürstenfeldbruck. Un policier et 5 ravisseurs y sont aussi tués.',
        'Trois ravisseurs sont arrêtés. Ils sont libérés plus tard, après le détournement d’un avion.',
        'Hommage aux 11 membres de l’équipe olympique d’Israël et au policier tués.',
      ],
      sources: ['wolff-2002', 'bpb-2022', 'bundesregierung-2022'],
    },
    {
      id: 'munich-cycle',
      titre: 'Munich, étape par étape',
      resume: 'Ce que les historiens relèvent : préparation, rôles, but, ruse, suites.',
      lines: [
        '**Avant** : ni plan de crise, ni unité spéciale, ni négociateur formé.',
        '**Ceux qui comptent** : la police relevait de la Bavière. L’armée, qui avait des tireurs entraînés, ne pouvait pas intervenir.',
        '**L’autre** : Septembre noir servait de façade à un autre groupe, le [[fatah|Fatah]].',
        'Ses chefs attendaient un succès de [[propagande]]. Des centaines de millions de téléspectateurs suivaient ces Jeux en direct.',
        '**Pendant** : les mêmes responsables parlaient au chef du commando et décidaient. Certains se sont offerts comme otages.',
        '**Conclure** : un départ vers Le Caire est promis. C’est une ruse, menée sans les moyens nécessaires.',
        'Une ruse contre des ravisseurs ne sert pas de modèle ici.',
        '**Après la crise**, la ministre de l’Intérieur reconnaît les retards en 2022. Des questions sont restées trop longtemps sans réponse.',
        'Le président allemand demande pardon pour les défauts de protection et d’explication. Un accord de 28 millions d’euros est conclu avec les familles.',
        'L’Allemagne crée ensuite une unité spéciale de police, le GSG 9.',
      ],
      sources: ['oberloskamp-2022', 'riegler-2022', 'wolff-2002', 'bundesregierung-2022', 'bpb-2022'],
    },
    {
      id: 'cuba',
      titre: 'Cuba, du 16 au 28 octobre 1962',
      resume: 'Un comité, un mot choisi, un canal discret.',
      lines: [
        '**Un groupe** : Kennedy réunit un comité restreint, et s’absente de certaines séances.',
        'Le 16 octobre, la discussion porte surtout sur une frappe.',
        'Le 27, d’après deux chercheurs, la frappe y trouve peu de soutien.',
        'Les chefs d’état-major, eux, voulaient bombarder. Les enregistrements de ces séances sont incomplets.',
        'Le 22 octobre, Kennedy annonce une [[quarantaine|quarantaine navale]] autour de Cuba. **Le mot est choisi.**',
        'Le mot [[blocus]] aurait supposé un état de guerre.',
        '**Répondre à l’offre acceptable** : deux lettres de Khrouchtchev arrivent. Kennedy répond surtout à la première.',
        'La seconde ajoutait les missiles américains de Turquie.',
        'Sa réponse dit seulement qu’un accord plus large pourra être discuté ensuite.',
        'L’idée vient de plusieurs conseillers, pas d’un seul.',
        'Le 27 octobre, Robert Kennedy reçoit l’ambassadeur soviétique. Le frère du président assure un **contact discret**.',
        'Il demande un engagement pour le lendemain. Il écrit que ce n’est pas un ultimatum, mais un constat.',
        '**L’issue** associe le retrait des missiles à une promesse américaine. Les États-Unis s’engagent à ne pas envahir Cuba. Le retrait est annoncé le 28 octobre.',
        'Il évoque les missiles américains en Turquie avec l’ambassadeur. Il affirme qu’il n’y aura « aucun marché ». Une assurance orale est pourtant donnée, hors de l’accord public.',
        '**Après** : une ligne directe relie ensuite la Maison-Blanche et le Kremlin.',
      ],
      sources: ['welch-blight-1987', 'sherwin-2012', 'state-historian-cuba', 'white-2007', 'frus-1962-d96', 'hershberg-1995'],
    },
    {
      id: 'reserves',
      titre: 'Les réserves',
      resume: 'De la chance, un secret, une commission d’historiens.',
      lines: [
        'La chance a aussi joué à Cuba. Un sous-marin soviétique a failli tirer une torpille nucléaire.',
        'Un avion américain a été abattu sans ordre de Moscou.',
        'La promesse concernant la Turquie reste secrète. Les responsables nient son existence pendant des années.',
        'Ce secret n’est pas un modèle. Voir la fiche « Honnêteté, confiance et filtre éthique ».',
        'Des historiens discutent aussi la version héroïque de la crise.',
        'Une commission d’historiens est annoncée en 2022 pour Munich. Elle doit réexaminer toutes les sources.',
        'Un cas historique illustre. Il ne prouve pas qu’une méthode marche.',
        'Les autres fiches présentent les recherches qui soutiennent ces pratiques.',
      ],
      sources: ['sherwin-2012', 'hershberg-1995', 'white-2007', 'bundesregierung-2022'],
    },
    {
      id: 'cycle',
      titre: 'Les leçons, dans le cycle',
      resume: 'Où retrouver chaque leçon.',
      lines: [
        'Séparer qui parle et qui décide : voir la fiche « Tenir sous pression ».',
        'La fiche sur l’autre aide à identifier le but de sa demande.',
        'Faire délibérer un groupe : voir la fiche « Décider et déléguer ».',
        'La fiche sur les échanges explique comment laisser une issue acceptable.',
        'Après un drame, réparer : voir la fiche « Débriefer et réparer ».',
      ],
      sources: [],
    },
  ],
  exemples: [],
  faireEviter: {
    lignes: [
      {
        situation: 'Qui parle, qui décide',
        faire: ['Un groupe délibère, un messager porte la parole.'],
        eviter: ['Les mêmes personnes parlent, décident, s’exposent.'],
      },
      {
        situation: 'Ce que veut l’autre',
        faire: ['Chercher le but derrière la demande.'],
        eviter: ['Ne regarder que la demande affichée.'],
      },
      {
        situation: 'Le plan B et la promesse',
        faire: ['Un plan préparé avant la crise.'],
        eviter: ['Promettre sans pouvoir tenir.'],
      },
      {
        situation: 'Après',
        faire: ['Ouvrir les dossiers, réparer vite.'],
        eviter: ['Laisser traîner les enquêtes.'],
      },
    ],
  },
  diapos,
};
