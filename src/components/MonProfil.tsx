import { useEffect, useMemo, useState } from 'react';
import { fr } from '../lib/text';
import { viewById } from '../routes';

/**
 * « Mon profil » : dix questions sur le stress, l'écoute et les émotions, puis deux ou trois fiches pour commencer.
 * Aucun score affiché, aucun envoi : les réponses restent dans le stockage local du navigateur.
 */

type Rep = 0 | 1 | 2;

const QUESTIONS: { id: string; texte: string; fiche: string }[] = [
  { id: 'coeur', texte: 'Avant une discussion difficile, mon cœur bat vite ou ma voix change.', fiche: 'stress' },
  { id: 'redescendre', texte: 'Après une tension, je mets longtemps à redescendre.', fiche: 'stress' },
  { id: 'oui', texte: 'Sous pression, je dis oui pour que ça s’arrête.', fiche: 'tenir-sous-pression' },
  { id: 'reponse', texte: 'Je prépare ma réponse pendant que l’autre parle.', fiche: 'ecouter-et-verifier' },
  { id: 'ferme', texte: 'Je pose surtout des questions qui appellent oui ou non.', fiche: 'ecouter-et-verifier' },
  { id: 'compris', texte: 'Je découvre après coup que l’autre avait compris autre chose.', fiche: 'un-engagement-clair' },
  { id: 'non', texte: 'J’ai du mal à refuser ou à exprimer mes souhaits.', fiche: 'empathie-et-affirmation' },
  { id: 'colere', texte: 'Ma colère part avant que je la remarque.', fiche: 'emotions' },
  { id: 'deviner', texte: 'Je devine ce que l’autre ressent, sans le lui demander.', fiche: 'emotions' },
  { id: 'revenir', texte: 'Après une dispute, j’attends que l’autre revienne vers moi.', fiche: 'debriefer-et-reparer' },
];

const CHOIX: { v: Rep; mot: string }[] = [
  { v: 2, mot: 'Souvent' },
  { v: 1, mot: 'Parfois' },
  { v: 0, mot: 'Rarement' },
];

const KEY = 'mon-profil';

function lire(): Record<string, Rep> {
  try {
    const brut = JSON.parse(localStorage.getItem(KEY) ?? '{}') as Record<string, unknown>;
    return Object.fromEntries(Object.entries(brut).filter(([, v]) => v === 0 || v === 1 || v === 2)) as Record<string, Rep>;
  } catch {
    return {};
  }
}

function telecharger(nom: string, texte: string) {
  const url = URL.createObjectURL(new Blob([texte], { type: 'text/plain;charset=utf-8' }));
  const a = document.createElement('a');
  a.href = url;
  a.download = nom;
  a.click();
  URL.revokeObjectURL(url);
}

export function MonProfil() {
  const [reps, setReps] = useState<Record<string, Rep>>(lire);

  useEffect(() => {
    try {
      if (Object.keys(reps).length) localStorage.setItem(KEY, JSON.stringify(reps));
      else localStorage.removeItem(KEY);
    } catch {
      /* stockage indisponible : les réponses restent le temps de la visite */
    }
  }, [reps]);

  const conseils = useMemo(() => {
    const poids: Record<string, number> = {};
    for (const q of QUESTIONS) poids[q.fiche] = (poids[q.fiche] ?? 0) + (reps[q.id] ?? 0);
    return Object.entries(poids)
      .filter(([, p]) => p >= 2)
      .sort((a, b) => b[1] - a[1])
      .slice(0, 3)
      .map(([id]) => viewById[id])
      .filter(Boolean);
  }, [reps]);

  const toutes = QUESTIONS.every((q) => q.id in reps);

  const exporter = () => {
    const lignes = QUESTIONS.map((q) => `${q.texte} : ${CHOIX.find((c) => c.v === reps[q.id])?.mot ?? 'sans réponse'}`);
    const fiches = conseils.map((v) => `Fiche ${v.num} : ${v.title}`);
    telecharger('mon-profil.txt', ['Mon profil', '', ...lignes, '', 'Fiches pour commencer :', ...fiches, ''].join('\n'));
  };

  return (
    <div className="profil">
      <p className="profil__note">{fr('Ni test, ni diagnostic, ni score. Les réponses restent sur cet appareil.')}</p>
      <ol className="profil__list">
        {QUESTIONS.map((q, i) => (
          <li key={q.id} className="profil__q lx-carte">
            <fieldset className="profil__set">
              <legend className="profil__aff">
                <span className="profil__n" aria-hidden="true">
                  {i + 1}
                </span>
                {fr(q.texte)}
              </legend>
              <div className="profil__choix lx-plateau">
                {CHOIX.map((c) => (
                  <label key={c.v} className="profil__opt">
                    <input
                      type="radio"
                      name={`profil-${q.id}`}
                      checked={reps[q.id] === c.v}
                      onChange={() => setReps((r) => ({ ...r, [q.id]: c.v }))}
                    />
                    <span className="lx-choix">{c.mot}</span>
                  </label>
                ))}
              </div>
            </fieldset>
          </li>
        ))}
      </ol>

      <div className="profil__result" aria-live="polite">
        {Object.keys(reps).length === 0 ? null : conseils.length ? (
          <>
            <p className="profil__titre">{fr(toutes ? 'Pour commencer :' : 'Pour commencer, d’après vos premières réponses :')}</p>
            <ul className="profil__fiches">
              {conseils.map((v) => (
                <li key={v.id}>
                  <a href={`#${v.id}`}>{fr(`Fiche ${v.num} : ${v.title}`)}</a>
                </li>
              ))}
            </ul>
          </>
        ) : (
          <p className="profil__titre">
            {fr('Rien ne ressort en particulier. Un bon début : ')}
            <a href="#posture-de-depart">{fr(`fiche 1, ${viewById['posture-de-depart']?.title ?? 'Posture de départ'}`)}</a>.
          </p>
        )}
      </div>

      {Object.keys(reps).length > 0 && (
        <div className="profil__actions">
          <button type="button" className="lx-touche lx-touche--petite" onClick={exporter}>
            Télécharger mes réponses
          </button>
          <button type="button" className="lx-touche lx-touche--petite" onClick={() => setReps({})}>
            Effacer mes réponses
          </button>
        </div>
      )}
    </div>
  );
}
