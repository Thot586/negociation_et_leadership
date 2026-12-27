import { useEffect, useRef } from 'react';
import { Gestes } from '../components/Gestes';
import { Icon } from '../components/Icon';
import { fr } from '../lib/text';
import { SlideView, Texte, nomGabarit, notesDe, titreDe } from './Slide';
import { HASH_COMPOSITION, etapesDe } from './deck';
import { departOrateur, usePresentation } from './usePresentation';

const saisie = (el: EventTarget | null) =>
  el instanceof HTMLElement && (el.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName));

/**
 * Vue orateur, dans une seconde fenêtre : diapositive courante, suivante, notes.
 * Synchronisée dans les deux sens avec la fenêtre du public. Ni minuteur ni durée.
 */
export function Speaker() {
  const p = usePresentation(departOrateur(), false);
  const { deck, idx, slide, etape } = p;
  const refs = useRef(p);
  refs.current = p;

  useEffect(() => {
    const on = (e: KeyboardEvent) => {
      if (e.ctrlKey || e.altKey || e.metaKey || saisie(e.target) || e.repeat) return;
      const t = e.target instanceof Element ? e.target : null;
      const surControle = !!t?.closest('a, button');
      const r = refs.current;
      const k = e.key.length === 1 ? e.key.toLowerCase() : e.key;
      if (['ArrowRight', 'ArrowDown', 'PageDown'].includes(k) || (['Enter', ' '].includes(k) && !e.shiftKey && !surControle)) r.suivant();
      else if (['ArrowLeft', 'ArrowUp', 'PageUp'].includes(k) || (k === ' ' && e.shiftKey && !surControle)) r.precedent();
      else if (k === 'Home') r.premier();
      else if (k === 'End') r.dernier();
      else if (k === 'b' || k === '.') r.basculerVoile('noir');
      else if (k === 'w') r.basculerVoile('blanc');
      else return;
      e.preventDefault();
    };
    window.addEventListener('keydown', on);
    return () => window.removeEventListener('keydown', on);
  }, []);

  useEffect(() => {
    const avant = document.title;
    document.title = 'Vue orateur';
    return () => {
      document.title = avant;
    };
  }, []);

  if (!slide) {
    return (
      <main className="orateur orateur--attente">
        <div className="pres__gestes pres__gestes--coin">
          <Gestes retour={HASH_COMPOSITION} />
        </div>
        <h1>Vue orateur</h1>
        <p>La présentation n’est pas encore ouverte.</p>
        <p>Ouvrez-la dans l’autre fenêtre.</p>
      </main>
    );
  }
  const suivante = deck[idx + 1];
  const max = etapesDe(slide);
  return (
    <div className="orateur">
      <header className="orateur__head">
        <div className="pres__gestes">
          <Gestes retour={HASH_COMPOSITION} />
        </div>
        <h1 className="orateur__where">
          <span>{fr(slide.module.titre)}</span>
          <span aria-hidden="true"> · </span>
          <span>{fr(slide.fiche.court)}</span>
        </h1>
        <p className="orateur__count">
          <strong>{idx + 1}</strong> / {deck.length}
          {max > 0 && <span className="orateur__etape"> · étape {etape} sur {max}</span>}
        </p>
      </header>

      <div className="orateur__grid">
        <section className="orateur__cour" aria-label="Diapositive en cours">
          <div className="orateur__cadre">
            <SlideView slide={slide} etape={etape} numero={idx + 1} total={deck.length} />
          </div>
        </section>

        <section className="orateur__notes lx-carte" aria-label="Notes">
          <h2>Notes</h2>
          <p>
            <Texte s={notesDe(slide)} />
          </p>
        </section>

        <section className="orateur__suite lx-creux" aria-label="Diapositive suivante">
          <h2>Suivante</h2>
          {suivante ? (
            <>
              <p className="orateur__suite-t">
                <span className="orateur__tag">{nomGabarit(suivante)}</span>
                {fr(titreDe(suivante))}
              </p>
              {suivante.kind === 'diapo' && suivante.diapo.puces && (
                <ul>
                  {suivante.diapo.puces.map((x, i) => (
                    <li key={i}>
                      <Texte s={x} />
                    </li>
                  ))}
                </ul>
              )}
            </>
          ) : (
            <p>C’est la dernière diapositive.</p>
          )}
        </section>
      </div>

      <div className="orateur__ctl" role="toolbar" aria-label="Commandes">
        <button type="button" className="lx-touche lx-touche--petite pbtn" onClick={p.precedent} aria-label="Précédent" disabled={idx === 0 && etape === 0}>
          <Icon name="left" />
        </button>
        <button type="button" className="lx-touche lx-touche--pleine pbtn pbtn--main" onClick={p.suivant} aria-label="Suivant" disabled={idx === deck.length - 1 && etape >= max}>
          <Icon name="right" />
        </button>
        <button type="button" className="lx-touche lx-touche--petite pbtn pbtn--txt" aria-pressed={p.voile === 'noir'} onClick={() => p.basculerVoile('noir')}>
          Écran noir
        </button>
        <button type="button" className="lx-touche lx-touche--petite pbtn pbtn--txt" aria-pressed={p.voile === 'blanc'} onClick={() => p.basculerVoile('blanc')}>
          Écran blanc
        </button>
      </div>
    </div>
  );
}
