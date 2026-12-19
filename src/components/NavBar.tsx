import { useEffect, useRef, useState } from 'react';
import { useTheme, type Theme } from '../hooks/useTheme';
import { fr } from '../lib/text';
import { ETAPES, VIEWS, VOLETS, neighbours, viewById, voletParId, type Route, type View } from '../routes';
import type { VoletId } from '../content/types';
import { Icon, type IconName } from './Icon';
import { PageStepper } from './PageStepper';

const THEMES: { id: Theme; label: string; icon: IconName }[] = [
  { id: 'clair', label: 'Clair', icon: 'sun' },
  { id: 'sombre', label: 'Sombre', icon: 'moon' },
  { id: 'auto', label: 'Comme l\'appareil', icon: 'auto' },
];

function useOutside(ref: React.RefObject<HTMLElement | null>, open: boolean, close: () => void) {
  useEffect(() => {
    if (!open) return;
    const onDown = (e: PointerEvent) => {
      if (ref.current && !ref.current.contains(e.target as Node)) close();
    };
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        close();
        ref.current?.querySelector<HTMLElement>('[aria-expanded]')?.focus();
      }
    };
    document.addEventListener('pointerdown', onDown);
    document.addEventListener('keydown', onKey);
    return () => {
      document.removeEventListener('pointerdown', onDown);
      document.removeEventListener('keydown', onKey);
    };
  }, [ref, open, close]);
}

/** Flèches haut et bas dans un menu ouvert. */
function menuKeys(e: React.KeyboardEvent<HTMLElement>) {
  if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
  const items = [...e.currentTarget.querySelectorAll<HTMLElement>('a, button')];
  const i = items.indexOf(document.activeElement as HTMLElement);
  const n = e.key === 'ArrowDown' ? (i + 1) % items.length : (i - 1 + items.length) % items.length;
  items[n]?.focus();
  e.preventDefault();
}

function ThemeMenu() {
  const { theme, setTheme } = useTheme();
  const [open, setOpen] = useState(false);
  const ref = useRef<HTMLDivElement>(null);
  useOutside(ref, open, () => setOpen(false));
  const current = THEMES.find((t) => t.id === theme) ?? THEMES[0];
  const changed = useRef(false);
  return (
    <div className="menu" ref={ref}>
      <button
        type="button"
        className="icon-btn"
        aria-haspopup="true"
        aria-expanded={open}
        aria-label={`Thème : ${current.label}. Changer le thème`}
        title={`Thème : ${current.label}`}
        onClick={() => setOpen((o) => !o)}
      >
        <span key={current.id} className={changed.current ? 'icon-swap' : undefined}>
          <Icon name={current.icon} />
        </span>
      </button>
      {open && (
        <ul className="menu__pop" role="menu" aria-label="Thème" onKeyDown={menuKeys}>
          {THEMES.map((t) => (
            <li key={t.id} role="none">
              <button
                type="button"
                role="menuitemradio"
                aria-checked={theme === t.id}
                className="menu__opt"
                autoFocus={theme === t.id}
                onClick={() => {
                  changed.current = true;
                  setTheme(t.id);
                  setOpen(false);
                }}
              >
                <Icon name={t.icon} />
                {t.label}
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

/** Choix du thème dans le plan, sur téléphone, où la barre n'a pas la place du bouton. */
function ThemeChoice() {
  const { theme, setTheme } = useTheme();
  return (
    <div className="gplan__theme" role="group" aria-label="Thème">
      {THEMES.map((t) => (
        <button key={t.id} type="button" aria-pressed={theme === t.id} onClick={() => setTheme(t.id)}>
          <Icon name={t.icon} />
          {t.label}
        </button>
      ))}
    </div>
  );
}

function BrandMark() {
  return (
    <svg viewBox="0 0 32 32" aria-hidden="true">
      <defs>
        <linearGradient id="bm" x1="0" x2="1">
          <stop offset="0" stopColor="var(--oc)" />
          <stop offset="0.5" stopColor="var(--ok)" />
          <stop offset="1" stopColor="var(--uc)" />
        </linearGradient>
      </defs>
      <rect x="3" y="13.5" width="26" height="5" rx="2.5" fill="url(#bm)" />
      <circle cx="16" cy="16" r="5.5" fill="var(--surface)" stroke="var(--ink)" strokeWidth="2" />
    </svg>
  );
}

function StepNum({ v, done, fresh = false }: { v: View; done: boolean; fresh?: boolean }) {
  return (
    <span className="step-num" style={{ '--tone': v.tone } as React.CSSProperties}>
      {v.kind === 'vrai-faux' ? '?' : v.num}
      {done && (
        <span className={`step-num__done${fresh ? ' is-fresh' : ''}`}>
          <Icon name="check" />
        </span>
      )}
    </span>
  );
}

function Arrows({ prev, next, className }: { prev: View | null; next: View | null; className?: string }) {
  return (
    <div className={`nav__arrows${className ? ` ${className}` : ''}`}>
      {prev ? (
        <a className="icon-btn icon-btn--framed" href={`#${prev.id}`} aria-label={`Précédent : ${prev.short}`} title={`Précédent : ${prev.short}`}>
          <Icon name="left" />
        </a>
      ) : (
        <span className="icon-btn icon-btn--framed is-off" aria-hidden="true">
          <Icon name="left" />
        </span>
      )}
      {next ? (
        <a className="icon-btn icon-btn--framed" href={`#${next.id}`} aria-label={`Suivant : ${next.short}`} title={`Suivant : ${next.short}`}>
          <Icon name="right" />
        </a>
      ) : (
        <span className="icon-btn icon-btn--framed is-off" aria-hidden="true">
          <Icon name="right" />
        </span>
      )}
    </div>
  );
}

/** Le plan du guide, groupé par partie. Négocier est rangé par étape du cycle. */
function groupes() {
  return VOLETS.map((v) => {
    const vues = VIEWS.filter((x) => x.volet === v.id);
    const etapes =
      v.id === 'negociation'
        ? ETAPES.map((e) => ({ label: e.label, vues: vues.filter((x) => x.kind === 'fiche' && x.phase === e.id) })).concat([
            { label: 'Pour finir', vues: vues.filter((x) => x.kind === 'vrai-faux') },
          ])
        : [{ label: '', vues }];
    return { volet: v, etapes: etapes.filter((e) => e.vues.length) };
  }).filter((g) => g.etapes.length);
}

const etapeDe = (v: View) => ETAPES.find((e) => e.id === v.phase)?.label;

/** Ce que la barre dit de la vue : la partie (et l'étape), le titre court, la place dans la partie. */
function repere(view: View) {
  if (view.kind === 'accueil') return { kicker: 'Accueil', titre: 'Choisir une fiche', compte: '' };
  if (view.kind === 'glossaire') return { kicker: 'Pour aller plus loin', titre: 'Glossaire et sources', compte: '' };
  const v = voletParId[view.volet as VoletId];
  const vues = VIEWS.filter((x) => x.volet === view.volet);
  const etape = view.volet === 'negociation' && view.kind === 'fiche' ? etapeDe(view) : undefined;
  return {
    kicker: etape ? `${v.label} · ${etape}` : v.label,
    titre: view.short,
    compte: `${vues.findIndex((x) => x.id === view.id) + 1} sur ${vues.length}`,
  };
}

/**
 * Une seule barre, fine et opaque. Elle se retire quand le lecteur descend et revient dès qu'il remonte.
 * À gauche, l'accueil ; au centre, où l'on est, qui ouvre le plan complet ; à droite, avancer et les outils.
 */
export function NavBar({
  route,
  visited,
  fresh,
  go,
}: {
  route: Route;
  visited: Set<string>;
  fresh: Set<string>;
  go: (hash: string) => void;
}) {
  const barRef = useRef<HTMLSpanElement>(null);
  const navRef = useRef<HTMLElement>(null);
  const [scrolled, setScrolled] = useState(false);
  const [hidden, setHidden] = useState(false);
  const [plan, setPlan] = useState(false);
  const planRef = useRef<HTMLDivElement>(null);
  useOutside(planRef, plan, () => setPlan(false));

  useEffect(() => {
    setPlan(false);
    setHidden(false);
  }, [route.view]);

  // Barre partiellement persistante : cachée en descendant, de retour dès quelques pixels de remontée.
  useEffect(() => {
    let last = window.scrollY;
    const on = () => {
      const y = window.scrollY;
      setScrolled(y > 4);
      const d = y - last;
      if (Math.abs(d) < 6) return;
      last = y;
      const focusDedans = !!navRef.current?.contains(document.activeElement);
      if (d > 0 && y > 120 && !focusDedans) setHidden(true);
      else if (d < 0) setHidden(false);
    };
    on();
    window.addEventListener('scroll', on, { passive: true });
    return () => window.removeEventListener('scroll', on);
  }, []);

  // Le plan ouvert ou le focus clavier dans la barre la gardent visible.
  const visible = !hidden || plan;
  useEffect(() => {
    document.documentElement.dataset.nav = visible ? 'visible' : 'cachee';
  }, [visible]);

  // Progression de la lecture dans la vue : un trait sous la barre, qui reste visible quand la barre se retire.
  useEffect(() => {
    const on = () => {
      const max = document.documentElement.scrollHeight - window.innerHeight;
      const p = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
      if (barRef.current) barRef.current.style.transform = `scaleX(${p})`;
    };
    on();
    window.addEventListener('scroll', on, { passive: true });
    const ro = new ResizeObserver(on);
    ro.observe(document.body);
    return () => {
      window.removeEventListener('scroll', on);
      ro.disconnect();
    };
  }, [route.view]);

  const view = viewById[route.view];
  const { prev, next } = neighbours(route.view);
  const ici = repere(view);
  const plans = groupes();

  return (
    <header
      className="nav"
      ref={navRef}
      data-scrolled={scrolled}
      data-hidden={!visible}
      onFocus={() => setHidden(false)}
    >
      <div className="nav__bar">
        <a className="nav__brand" href="#accueil" aria-label="Accueil" aria-current={route.view === 'accueil' ? 'page' : undefined}>
          <span className="brand-mark">
            <BrandMark />
          </span>
          <span className="nav__brand-text">Négociation et leadership</span>
        </a>

        <div className="where" ref={planRef}>
          <button
            type="button"
            className="where__btn"
            aria-expanded={plan}
            aria-controls="plan"
            aria-label={`${ici.kicker}, ${ici.titre}${ici.compte ? `, fiche ${ici.compte}` : ''}. Ouvrir le plan du guide`}
            onClick={() => setPlan((o) => !o)}
            style={{ '--tone': view.tone } as React.CSSProperties}
          >
            {(view.kind === 'fiche' || view.kind === 'vrai-faux') && <StepNum v={view} done={false} />}
            <span className="where__txt" aria-hidden="true">
              <span className="where__kicker">{fr(ici.kicker)}</span>
              <span className="where__title">{fr(ici.titre)}</span>
            </span>
            {ici.compte && (
              <span className="where__count" aria-hidden="true">
                {ici.compte}
              </span>
            )}
            <Icon name="chevron" />
          </button>
          {plan && (
            <nav className="gplan" id="plan" aria-label="Plan du guide" onKeyDown={menuKeys}>
              <a className="gplan__home" href="#accueil" aria-current={route.view === 'accueil' ? 'page' : undefined}>
                <Icon name="home" />
                Accueil
              </a>
              <div className="gplan__cols">
                {plans.map((g) => (
                  <section className="gplan__part" key={g.volet.id} style={{ '--tone': `var(--tone-${g.volet.id})` } as React.CSSProperties}>
                    <h2 className="gplan__h">{fr(g.volet.label)}</h2>
                    {g.etapes.map((e) => (
                      <div className="gplan__etape" key={e.label || g.volet.id}>
                        {e.label && <p className="gplan__etape-t">{fr(e.label)}</p>}
                        <ul>
                          {e.vues.map((s) => (
                            <li key={s.id}>
                              <a href={`#${s.id}`} aria-current={s.id === view.id ? 'page' : undefined} autoFocus={s.id === view.id}>
                                <StepNum v={s} done={visited.has(s.id) && s.id !== view.id} fresh={fresh.has(s.id)} />
                                <span>{fr(s.short)}</span>
                                {visited.has(s.id) && s.id !== view.id && <span className="visually-hidden"> (déjà vue)</span>}
                              </a>
                            </li>
                          ))}
                        </ul>
                      </div>
                    ))}
                  </section>
                ))}
              </div>
              <div className="gplan__foot">
                <a href="#glossaire" aria-current={route.view === 'glossaire' ? 'page' : undefined}>
                  <Icon name="book" />
                  Glossaire et sources
                </a>
                <a href="#/presenter">
                  <Icon name="present" />
                  Présenter
                </a>
                <ThemeChoice />
              </div>
            </nav>
          )}
        </div>

        <div className="nav__end">
          <PageStepper view={route.view} go={go} />
          <Arrows prev={prev} next={next} />
          <a
            className="icon-btn nav__tool"
            href="#glossaire"
            aria-label="Glossaire"
            title="Glossaire"
            aria-current={route.view === 'glossaire' ? 'page' : undefined}
          >
            <Icon name="book" />
          </a>
          <a className="icon-btn nav__tool" href="#/presenter" aria-label="Présenter" title="Présenter">
            <Icon name="present" />
          </a>
          <ThemeMenu />
        </div>
      </div>
      <div className="nav__progress" aria-hidden="true">
        <span ref={barRef} />
      </div>
    </header>
  );
}
