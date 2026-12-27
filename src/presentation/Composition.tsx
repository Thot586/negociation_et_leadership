import { useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react';
import { suisLaBarre } from '../../vendor/socle/barre.js';
import { Gestes } from '../components/Gestes';
import { Icon, type IconName } from '../components/Icon';
import { useTheme, type Theme } from '../hooks/useTheme';
import { fr } from '../lib/text';
import {
  HASH_IMPRIMER,
  ajouter,
  buildDeck,
  chargerReprise,
  chargerSeance,
  ficheParId,
  garderSeance,
  hashDeck,
  modulesAvecFiches,
} from './deck';

const THEMES: { id: Theme; label: string; icon: IconName }[] = [
  { id: 'clair', label: 'Clair', icon: 'sun' },
  { id: 'sombre', label: 'Sombre', icon: 'moon' },
  { id: 'auto', label: 'Comme l’appareil', icon: 'auto' },
];

const pluriel = (n: number, un: string, plusieurs: string) => `${n} ${n > 1 ? plusieurs : un}`;

function CaseModule({ ids, seance, basculer }: { ids: string[]; seance: string[]; basculer: (ids: string[], on: boolean) => void }) {
  const ref = useRef<HTMLInputElement>(null);
  const n = ids.filter((i) => seance.includes(i)).length;
  useEffect(() => {
    if (ref.current) ref.current.indeterminate = n > 0 && n < ids.length;
  }, [n, ids.length]);
  return (
    <label className="comp__tout">
      <input ref={ref} type="checkbox" checked={n === ids.length} onChange={(e) => basculer(ids, e.target.checked)} />
      <span>Toute la partie</span>
    </label>
  );
}

/** Écran de composition : les fiches rangées en modules, à cocher pour composer la séance. */
export function Composition() {
  const [seance, setSeance] = useState<string[]>(chargerSeance);
  const reprise = useMemo(chargerReprise, []);
  const { theme, setTheme } = useTheme();
  const modules = useMemo(modulesAvecFiches, []);
  const deck = useMemo(() => buildDeck(seance), [seance]);
  const barre = useRef<HTMLElement>(null);
  // Le socle mesure la barre : elle reste en haut tant qu'elle prend peu de hauteur.
  useLayoutEffect(() => (barre.current ? suisLaBarre(barre.current) : undefined), []);

  useEffect(() => {
    garderSeance(seance);
  }, [seance]);

  useEffect(() => {
    const avant = document.title;
    document.title = 'Présenter · Négociation et leadership';
    return () => {
      document.title = avant;
    };
  }, []);

  const basculer = (ids: string[], on: boolean) =>
    setSeance((s) => (on ? ids.reduce(ajouter, s) : s.filter((x) => !ids.includes(x))));
  const deplacer = (i: number, d: -1 | 1) =>
    setSeance((s) => {
      const j = i + d;
      if (j < 0 || j >= s.length) return s;
      const n = [...s];
      [n[i], n[j]] = [n[j], n[i]];
      return n;
    });

  const lancer = () => {
    if (deck.length) location.hash = hashDeck(deck[0].key, 0, false);
  };
  const reprendre = () => {
    if (reprise) location.hash = hashDeck(reprise.key, reprise.etape, reprise.seul);
  };
  const present = THEMES.find((t) => t.id === theme) ?? THEMES[0];
  const ficheRepr = reprise ? ficheParId(reprise.key.split('/')[0]) : undefined;
  const nbReprise = reprise ? buildDeck(reprise.seance) : [];

  return (
    <div className="comp">
      <header className="comp__top barre-fixe" ref={barre}>
        <Gestes retour="#accueil" />
        <button
          type="button"
          className="lx-touche lx-touche--petite icon-btn"
          aria-label={`Thème : ${present.label}. Changer le thème`}
          title={`Thème : ${present.label}`}
          onClick={() => setTheme(THEMES[(THEMES.findIndex((t) => t.id === theme) + 1) % THEMES.length].id)}
        >
          <Icon name={present.icon} />
        </button>
      </header>

      <main className="comp__main" id="contenu">
        <div className="comp__head">
          <h1>Présenter</h1>
          <p>Cochez les fiches de la séance. Elles passent dans l’ordre du guide.</p>
        </div>

        {reprise && ficheRepr && (
          <section className="comp__reprise lx-carte" aria-label="Reprendre">
            <div>
              <p className="comp__reprise-t">Reprendre la dernière présentation</p>
              <p className="comp__reprise-d">
                {fr(ficheRepr.court)}, diapositive {Math.max(1, nbReprise.findIndex((s) => s.key === reprise.key) + 1)} sur {nbReprise.length}
              </p>
            </div>
            <button type="button" className="lx-touche lx-touche--petite" onClick={reprendre}>
              <Icon name="play" />
              Reprendre
            </button>
          </section>
        )}

        <div className="comp__modules">
          {modules.map(({ module, fiches }) => {
            const ids = fiches.filter((f) => f.diapos.length > 0).map((f) => f.id);
            return (
              <section key={module.id} className="comp__module lx-carte" style={{ '--ton': module.ton } as React.CSSProperties} aria-labelledby={`m-${module.id}`}>
                <div className="comp__module-head">
                  <h2 id={`m-${module.id}`}>{fr(module.titre)}</h2>
                  {ids.length > 1 && <CaseModule ids={ids} seance={seance} basculer={basculer} />}
                </div>
                <ul>
                  {fiches.map((f) => {
                    const vide = f.diapos.length === 0;
                    const rang = seance.indexOf(f.id);
                    return (
                      <li key={f.id}>
                        <label className="comp__fiche" data-off={vide}>
                          <input
                            type="checkbox"
                            checked={rang >= 0}
                            disabled={vide}
                            onChange={(e) => basculer([f.id], e.target.checked)}
                          />
                          <span className="comp__fiche-t">
                            <span>{fr(f.titre)}</span>
                            <small>{vide ? 'Pas encore de diapositives' : pluriel(f.diapos.length, 'diapositive', 'diapositives')}</small>
                          </span>
                          {rang >= 0 && (
                            <span className="comp__rang" aria-label={`Position ${rang + 1} dans la séance`}>
                              {rang + 1}
                            </span>
                          )}
                        </label>
                      </li>
                    );
                  })}
                </ul>
              </section>
            );
          })}
        </div>

        {seance.length > 1 && (
          <section className="comp__ordre lx-carte" aria-labelledby="ordre-t">
            <h2 id="ordre-t">Ordre de la séance</h2>
            <ol>
              {seance.map((id, i) => {
                const f = ficheParId(id);
                return (
                  <li key={id}>
                    <span className="comp__rang">{i + 1}</span>
                    <span className="comp__ordre-t">{fr(f?.court ?? id)}</span>
                    <button type="button" className="lx-touche lx-touche--petite icon-btn" onClick={() => deplacer(i, -1)} disabled={i === 0} aria-label={`Monter : ${f?.court ?? id}`}>
                      <Icon name="up" />
                    </button>
                    <button type="button" className="lx-touche lx-touche--petite icon-btn" onClick={() => deplacer(i, 1)} disabled={i === seance.length - 1} aria-label={`Descendre : ${f?.court ?? id}`}>
                      <span className="comp__down">
                        <Icon name="up" />
                      </span>
                    </button>
                  </li>
                );
              })}
            </ol>
          </section>
        )}
      </main>

      <div className="comp__bar lx-socle">
        <p className="comp__sum" role="status">
          {seance.length === 0
            ? 'Aucune fiche choisie'
            : `${pluriel(seance.length, 'fiche', 'fiches')}, ${pluriel(deck.length, 'diapositive', 'diapositives')}`}
        </p>
        {seance.length > 0 && (
          <button type="button" className="lx-touche lx-touche--petite" onClick={() => setSeance([])}>
            Tout décocher
          </button>
        )}
        <a className={`lx-touche lx-touche--petite${seance.length === 0 ? ' is-off' : ''}`} href={HASH_IMPRIMER} aria-disabled={seance.length === 0} onClick={(e) => seance.length === 0 && e.preventDefault()}>
          <Icon name="print" />
          Imprimer
        </a>
        <button type="button" className="lx-touche lx-touche--pleine comp__lancer" onClick={lancer} disabled={deck.length === 0}>
          <Icon name="present" />
          Lancer
        </button>
      </div>
    </div>
  );
}
