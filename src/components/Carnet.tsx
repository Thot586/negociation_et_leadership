import { useEffect, useState } from 'react';
import { fr } from '../lib/text';

/**
 * Carnet de débriefing : trois questions après chaque négociation importante.
 * Les notes restent dans le stockage local du navigateur : aucun envoi, aucun compte. Export en texte possible.
 */

type Note = { id: string; date: string; marche: string; change: string; regle: string };

const KEY = 'carnet-debriefing';

const CHAMPS: { k: 'marche' | 'change' | 'regle'; label: string }[] = [
  { k: 'marche', label: 'Qu’est-ce qui a marché ?' },
  { k: 'change', label: 'Qu’est-ce que je change la prochaine fois ?' },
  { k: 'regle', label: 'Quelle règle je garde ?' },
];

function lire(): Note[] {
  try {
    const brut = JSON.parse(localStorage.getItem(KEY) ?? '[]') as unknown;
    return Array.isArray(brut) ? (brut as Note[]).filter((n) => n && typeof n.id === 'string') : [];
  } catch {
    return [];
  }
}

const aujourdhui = () => new Date().toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' });

export function Carnet() {
  const [notes, setNotes] = useState<Note[]>(lire);
  const [brouillon, setBrouillon] = useState({ marche: '', change: '', regle: '' });
  const [confirmer, setConfirmer] = useState(false);

  useEffect(() => {
    try {
      if (notes.length) localStorage.setItem(KEY, JSON.stringify(notes));
      else localStorage.removeItem(KEY);
    } catch {
      /* stockage indisponible : les notes restent le temps de la visite */
    }
  }, [notes]);

  const vide = !brouillon.marche.trim() && !brouillon.change.trim() && !brouillon.regle.trim();

  const ajouter = (e: React.FormEvent) => {
    e.preventDefault();
    if (vide) return;
    setNotes((n) => [{ id: String(Date.now()), date: aujourdhui(), ...brouillon }, ...n]);
    setBrouillon({ marche: '', change: '', regle: '' });
  };

  const exporter = () => {
    const texte = notes
      .map((n) => [n.date, ...CHAMPS.map((c) => `${c.label} ${n[c.k] || '-'}`)].join('\n'))
      .join('\n\n');
    const url = URL.createObjectURL(new Blob([`Mon carnet de débriefing\n\n${texte}\n`], { type: 'text/plain;charset=utf-8' }));
    const a = document.createElement('a');
    a.href = url;
    a.download = 'carnet-de-debriefing.txt';
    a.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div className="carnet">
      <p className="profil__note">{fr('Les notes restent sur cet appareil. Écrire sans nom de personne.')}</p>
      <form className="carnet__form" onSubmit={ajouter}>
        {CHAMPS.map((c) => (
          <label key={c.k} className="carnet__champ">
            <span className="carnet__label">{fr(c.label)}</span>
            <textarea
              className="lx-champ"
              rows={2}
              value={brouillon[c.k]}
              onChange={(e) => setBrouillon((b) => ({ ...b, [c.k]: e.target.value }))}
            />
          </label>
        ))}
        <button type="submit" className="lx-touche lx-touche--pleine" disabled={vide}>
          Garder cette note
        </button>
      </form>

      {notes.length > 0 && (
        <>
          <ol className="carnet__notes">
            {notes.map((n) => (
              <li key={n.id} className="carnet__note lx-carte">
                <p className="carnet__date">{n.date}</p>
                <dl>
                  {CHAMPS.filter((c) => n[c.k]).map((c) => (
                    <div key={c.k}>
                      <dt>{fr(c.label)}</dt>
                      <dd>{n[c.k]}</dd>
                    </div>
                  ))}
                </dl>
                <button type="button" className="lx-touche lx-touche--petite" onClick={() => setNotes((all) => all.filter((x) => x.id !== n.id))}>
                  Supprimer cette note
                </button>
              </li>
            ))}
          </ol>
          <div className="profil__actions">
            <button type="button" className="lx-touche lx-touche--petite" onClick={exporter}>
              Télécharger le carnet
            </button>
            {confirmer ? (
              <button
                type="button"
                className="lx-touche lx-touche--petite carnet__effacer"
                onClick={() => {
                  setNotes([]);
                  setConfirmer(false);
                }}
              >
                Confirmer : tout effacer
              </button>
            ) : (
              <button type="button" className="lx-touche lx-touche--petite" onClick={() => setConfirmer(true)}>
                Tout effacer
              </button>
            )}
          </div>
        </>
      )}
    </div>
  );
}
