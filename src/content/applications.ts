import type { Fiche } from './types';

type Application = {
  situation: string;
  objectif: string;
  question: string;
  reponse: [string, string];
  geste: string;
};

/** Exemples fictifs de transposition. Chaque correction renvoie au geste travaillé. */
const applications: Record<string, Application> = {
  'posture-de-depart': {
    situation: 'Une collègue conteste la date d’un rendu.',
    objectif: 'Poser une question avant de faire une proposition.',
    question: 'Que lui demander avant de proposer une autre date ?',
    reponse: ['« Qu’est-ce qui te met en difficulté avec cette date ? »', 'La réponse aide à découvrir la contrainte avant de proposer.'],
    geste: 'question-avant',
  },
  stress: {
    situation: 'Votre voix monte pendant une discussion de travail.',
    objectif: 'Proposer une pause et préciser la reprise.',
    question: 'Comment demander une pause sans laisser la suite en suspens ?',
    reponse: ['« J’ai besoin d’une pause. Reprenons après le déjeuner. »', 'Une heure de reprise rend la suite prévisible.'],
    geste: 'pause',
  },
  'ecouter-et-verifier': {
    situation: 'M. dit que le trajet rend le rendez-vous difficile.',
    objectif: 'Redire l’idée et laisser la personne la corriger.',
    question: 'Quelle reformulation permet de vérifier ce que M. voulait dire ?',
    reponse: ['« Si je comprends, c’est le trajet qui pose problème ? »', 'La reformulation lui laisse préciser ce qui complique le trajet.'],
    geste: 'reformuler',
  },
  emotions: {
    situation: 'Une personne hausse le ton après votre proposition.',
    objectif: 'Demander quelle limite est en jeu.',
    question: 'Quelle question permet de vérifier ce qui bloque ?',
    reponse: ['« Quel point de cette proposition vous pose problème ? »', 'La colère peut attirer l’attention. La réponse précise la limite.'],
    geste: 'colere-autre',
  },
  'empathie-et-affirmation': {
    situation: 'Un collègue demande un échange de garde. Vous avez un engagement.',
    objectif: 'Dire ce que vous avez compris et poser votre limite.',
    question: 'Comment lui répondre en tenant compte des deux contraintes ?',
    reponse: ['« Je vois pourquoi tu as besoin du changement. Je suis déjà engagé ce jour-là. »', 'Les deux contraintes restent explicites. Une autre date reste discutable.'],
    geste: 'les-deux',
  },
  'mon-etat-et-mon-but': {
    situation: 'Vous demandez le mardi pour aider un proche chaque semaine.',
    objectif: 'Distinguer votre demande du besoin qu’elle sert.',
    question: 'Quel besoin pourriez-vous satisfaire avec un autre jour ?',
    reponse: ['Disposer d’un créneau régulier pour aider votre proche.', 'Nommer le besoin laisse plusieurs jours possibles pour y répondre.'],
    geste: 'demande-besoin',
  },
  'sans-accord-et-pouvoir': {
    situation: 'Un prestataire dit pouvoir tenir votre délai si aucun accord n’aboutit.',
    objectif: 'Vérifier si la solution de repli est disponible.',
    question: 'Que vérifier avant de compter sur le prestataire ?',
    reponse: ['Confirmer la disponibilité, la date et le coût.', 'Ces réponses aident à comparer le repli à l’accord proposé.'],
    geste: 'faisable',
  },
  'l-autre-et-ceux-qui-comptent': {
    situation: 'Votre interlocutrice accepte un devis. Son collègue doit encore le signer.',
    objectif: 'Distinguer la personne qui négocie et celle qui décide.',
    question: 'Que demander avant de considérer le devis comme accepté ?',
    reponse: ['« Qui doit confirmer, et à quel moment ? »', 'L’accord oral et l’autorisation finale peuvent relever de personnes différentes.'],
    geste: 'qui-decide',
  },
  'ce-qui-peut-s-echanger': {
    situation: 'L’un préfère un paiement rapide. L’autre tient au délai de livraison.',
    objectif: 'Proposer un échange qui tient compte des deux priorités.',
    question: 'Que pouvez-vous mettre dans la même proposition ?',
    reponse: ['Un paiement plus rapide avec une date de livraison avancée.', 'Vérifier si les deux parties gagnent sur leur priorité.'],
    geste: 'echanger',
  },
  'agrandir-et-premiere-offre': {
    situation: 'Un fournisseur ouvre sur le prix. Les services restent à définir.',
    objectif: 'Nommer les sujets qui changent la valeur de l’offre.',
    question: 'Que mettre sur la table avant de répondre au prix ?',
    reponse: ['Préciser le délai, les services inclus et les conditions du paiement.', 'Ces sujets peuvent changer la valeur de l’offre pour chacun.'],
    geste: 'tout-sur-la-table',
  },
  'tenir-sous-pression': {
    situation: 'L’autre partie exige une réponse avant la fin de l’appel.',
    objectif: 'Proposer un délai précis pour examiner l’offre.',
    question: 'Quelle réponse permet de reprendre le dossier sans céder sur-le-champ ?',
    reponse: ['« Je prends le temps de vérifier. Je vous réponds demain matin. »', 'Un moment de reprise organise la suite sans engager l’accord.'],
    geste: 'ralentir',
  },
  'honnetete-et-confiance': {
    situation: 'Un délai annoncé est possible uniquement avec un supplément.',
    objectif: 'Repérer l’information qui change le sens de l’offre.',
    question: 'Que faut-il dire pour que le délai soit compris correctement ?',
    reponse: ['Nommer le supplément au moment d’annoncer le délai.', 'Le délai seul peut laisser croire qu’il est compris dans le prix.'],
    geste: 'demi-verite',
  },
  'un-engagement-clair': {
    situation: 'Le groupe conclut par « quelqu’un enverra les documents bientôt ».',
    objectif: 'Formuler un engagement dont la réalisation peut être vérifiée.',
    question: 'Quels éléments faut-il préciser dans le compte rendu ?',
    reponse: ['« L. envoie le devis et ses annexes avant vendredi. »', 'L’écrit précise la personne, ce qui doit partir et l’échéance.'],
    geste: 'qui-quoi-quand',
  },
  'debriefer-et-reparer': {
    situation: 'Un échange a abouti. La réunion a pourtant dérapé au début.',
    objectif: 'Nommer un point à garder et un changement à essayer.',
    question: 'Quelle observation permet de préparer le prochain échange ?',
    reponse: ['« La reformulation a aidé. La prochaine fois, je la ferai avant l’offre. »', 'Le retour relie un geste observé au prochain essai.'],
    geste: 'debrief',
  },
  'securite-psychologique': {
    situation: 'Une collègue signale un doute après l’annonce d’une décision.',
    objectif: 'Formuler une réponse qui autorise la discussion du doute.',
    question: 'Comment répondre à cette collègue devant le groupe ?',
    reponse: ['« Merci de l’avoir dit. Qu’est-ce qui te fait douter ? »', 'Remercier puis vérifier donne une place au signalement dans la discussion.'],
    geste: 'remercier',
  },
  'donner-et-recevoir-un-retour': {
    situation: 'Il manque une pièce jointe dans un dossier envoyé.',
    objectif: 'Décrire un fait et son effet sur le travail.',
    question: 'Que dire pour que le collègue puisse agir sur le problème ?',
    reponse: ['« L’annexe manque. La personne qui valide doit attendre avant de relire. »', 'Le fait et son effet indiquent ce qui doit être corrigé.'],
    geste: 'fait',
  },
  'decider-et-deleguer': {
    situation: 'Un groupe doit choisir. Une seule personne connaît les coûts réels.',
    objectif: 'Faire circuler l’information qui manque au groupe.',
    question: 'Quelle question poser avant la décision ?',
    reponse: ['« Qu’est-ce que toi seul sais sur les coûts ? »', 'La réponse apporte une information nouvelle pour le reste du groupe.'],
    geste: 'seul-a-savoir',
  },
  'equipe-de-soins': {
    situation: 'Une collègue dit « Je suis inquiète » pendant la transmission.',
    objectif: 'Accueillir une alerte et demander ce qui la motive.',
    question: 'Que dire pour que l’équipe puisse examiner son inquiétude ?',
    reponse: ['« Merci, dis-m’en plus. Qu’as-tu observé ? »', 'L’équipe peut examiner le fait qui motive l’alerte.'],
    geste: 'inquiet',
  },
  'avec-les-patients': {
    situation: 'Une personne dit qu’elle ne veut pas du soin proposé.',
    objectif: 'Formuler une question qui lui permet d’expliquer son refus.',
    question: 'Que demander pour comprendre ce qui compte dans son choix ?',
    reponse: ['« Qu’est-ce qui vous inquiète dans le soin proposé ? »', 'La réponse donne accès à ses raisons avant de poursuivre l’échange.'],
    geste: 'raisons',
  },
  'en-famille': {
    situation: 'Une tâche convenue reste à faire et vous devez partir.',
    objectif: 'Formuler une demande à partir d’un fait et d’un ressenti.',
    question: 'Comment en parler sans porter de jugement sur l’autre ?',
    reponse: ['« La vaisselle reste. Je suis pressé. Peux-tu t’en charger ce soir ? »', 'Le fait, le ressenti et la demande donnent une suite concrète.'],
    geste: 'entree',
  },
  'jeune-entreprise': {
    situation: 'Deux personnes veulent s’associer. Leur temps disponible diffère.',
    objectif: 'Nommer les engagements à mettre par écrit.',
    question: 'Que faut-il préciser ensemble avant de commencer ?',
    reponse: ['Écrire les parts, les rôles, le temps et l’argent engagés.', 'Chacun peut vérifier ce que l’autre a compris de l’engagement.'],
    geste: 'ecrit',
  },
  'entre-cultures': {
    situation: 'Votre interlocutrice repousse le moment de parler du prix.',
    objectif: 'Vérifier sa préférence sans supposer la raison du délai.',
    question: 'Quelle question permet de convenir d’une manière de procéder ?',
    reponse: ['« Quels sujets souhaitez-vous aborder avant de parler du prix ? »', 'Sa réponse précise l’ordre qui lui convient pour cette discussion.'],
    geste: 'demander',
  },
  'munich-et-cuba': {
    situation: 'Les récits de Munich et de Cuba décrivent plusieurs interlocuteurs.',
    objectif: 'Comparer le rôle de ceux qui parlent et de ceux qui décident.',
    question: 'Quelle distinction chercher dans les deux récits ?',
    reponse: ['Distinguer le porte-parole, les décideurs et les personnes pouvant bloquer.', 'Ce repère aide à lire les cas, sans prouver une méthode.'],
    geste: 'roles',
  },
  's-entrainer-et-progresser': {
    situation: 'Un jeu de rôle s’est mal passé au moment de reformuler.',
    objectif: 'Définir un geste précis pour le prochain essai.',
    question: 'Quel retour peut guider le prochain jeu de rôle ?',
    reponse: ['Rejouer le même passage. Reformuler, puis vérifier avec l’autre.', 'Une observation précise permet de comparer les deux essais.'],
    geste: 'pratique',
  },
};

export function applicationDe(fiche: Fiche) {
  const application = applications[fiche.id];
  if (!application) return undefined;
  const sources = fiche.essentiel.gestes.find((geste) => geste.id === application.geste)?.sources ?? [];
  return { ...application, sources };
}
