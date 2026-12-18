import { useEffect, useLayoutEffect, useRef, useState } from 'react';
import { useTheme, type Theme } from '../hooks/useTheme';
import { fr } from '../lib/text';
import { VIEWS, VOLETS, neighbours, viewById, voletParId, type Route, type View } from '../routes';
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

/**
 * Barre fixe et opaque.
 * Ligne 1 : accueil, les volets, glossaire, thème.
 * Ligne 2 : les fiches du volet en cours, la fiche affichée, précédent et suivant.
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
  const segRef = useRef<HTMLElement>(null);
  const stepsRef = useRef<HTMLOListElement>(null);
  const barRef = useRef<HTMLSpanElement>(null);
  const [thumb, setThumb] = useState<{ x: number; w: number } | null>(null);
  const [mark, setMark] = useState<{ x: number; w: number } | null>(null);
  const [scrolled, setScrolled] = useState(false);
  const [pick, setPick] = useState(false);
  const pickRef = useRef<HTMLDivElement>(null);
  useOutside(pickRef, pick, () => setPick(false));

  useEffect(() => {
    const on = () => setScrolled(window.scrollY > 4);
    on();
    window.addEventListener('scroll', on, { passive: true });
    return () => window.removeEventListener('scroll', on);
  }, []);

  useEffect(() => setPick(false), [route.view]);

  // Trop de fiches pour la largeur disponible : la liste se replie en menu, sans rien cacher sous les boutons.
  const [crowded, setCrowded] = useState(false);
  useLayoutEffect(() => {
    const inner = document.querySelector<HTMLElement>('.nav__sub-inner');
    const ol = stepsRef.current;
    if (!inner || !ol) return;
    const check = () => {
      const cs = getComputedStyle(inner);
      const gap = parseFloat(cs.columnGap || cs.gap) || 0;
      const kids = Array.from(inner.children) as HTMLElement[];
      const autres = kids.filter((k) => !k.classList.contains('steps-nav') && !k.classList.contains('pick') && k.offsetWidth > 0);
      const pris = autres.reduce((n, k) => n + k.offsetWidth, 0) + gap * autres.length;
      const dispo = inner.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - pris;
      setCrowded(ol.scrollWidth > dispo + 1);
    };
    check();
    const ro = new ResizeObserver(check);
    ro.observe(inner);
    ro.observe(ol);
    return () => ro.disconnect();
  }, [route.view]);

  // Hauteur réelle de la seconde ligne : sur petit écran, le titre de la fiche peut passer sur 2 lignes.
  // Le contenu, les ancres et les titres collés se calent sur cette hauteur mesurée.
  useLayoutEffect(() => {
    const sub = document.querySelector<HTMLElement>('.nav__sub');
    if (!sub) return;
    const root = document.documentElement;
    const measure = () => {
      // Hauteur naturelle : celle de la feuille de style, ou celle du contenu quand la ligne s'adapte.
      root.style.removeProperty('--sub-h');
      root.style.setProperty('--sub-h', `${Math.round(sub.getBoundingClientRect().height)}px`);
    };
    measure();
    const ro = new ResizeObserver(measure);
    ro.observe(sub);
    return () => {
      ro.disconnect();
      root.style.removeProperty('--sub-h');
    };
  }, []);

  // Le curseur du volet et le trait de la partie glissent vers l'élément actif.
  useLayoutEffect(() => {
    const place = () => {
      const a = segRef.current?.querySelector<HTMLElement>('[aria-current="true"]');
      setThumb(a ? { x: a.offsetLeft, w: a.offsetWidth } : null);
      const s = stepsRef.current?.querySelector<HTMLElement>('[aria-current="page"]');
      setMark(s ? { x: s.offsetLeft + 10, w: s.offsetWidth - 20 } : null);
    };
    place();
    const ro = new ResizeObserver(place);
    if (segRef.current) ro.observe(segRef.current);
    if (stepsRef.current) ro.observe(stepsRef.current);
    return () => ro.disconnect();
  }, [route.view]);

  // Progression de la lecture dans la vue : un trait sous la barre.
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
  // Hors fiche (accueil, glossaire), la barre montre le premier volet qui a des fiches.
  const volet = view.volet ?? VOLETS.find((v) => VIEWS.some((x) => x.volet === v.id))?.id ?? VOLETS[0].id;
  const voletInfo = voletParId[volet];
  const steps = VIEWS.filter((v) => v.volet === volet);
  const { prev, next } = neighbours(route.view);
  const inSteps = steps.some((s) => s.id === view.id);

  return (
    <header className="nav" data-scrolled={scrolled} data-crowded={crowded}>
      <div className="nav__bar">
        <a className="nav__brand" href="#accueil" aria-current={route.view === 'accueil' ? 'page' : undefined}>
          <span className="brand-mark">
            <BrandMark />
          </span>
          <span className="nav__brand-text">Négociation et leadership</span>
        </a>

        <nav className="seg" aria-label="Les volets" ref={segRef}>
          {thumb && <span className="seg__thumb" style={{ transform: `translateX(${thumb.x - 4}px)`, width: thumb.w }} />}
          {VOLETS.map((v, i) => {
            const first = VIEWS.find((x) => x.volet === v.id);
            const on = view.volet === v.id;
            const inner = (
              <>
                <span className="seg__num">{i + 1}</span>
                <span className="seg__label seg__label--full">{v.label}</span>
                <span className="seg__label seg__label--short" aria-hidden="true">
                  {v.court}
                </span>
              </>
            );
            return first ? (
              <a key={v.id} className="seg__item" href={`#${first.id}`} aria-label={v.label} aria-current={on ? 'true' : undefined}>
                {inner}
              </a>
            ) : (
              <span key={v.id} className="seg__item is-off" aria-disabled="true">
                {inner}
              </span>
            );
          })}
        </nav>

        <div className="nav__tools">
          <a
            className="icon-btn"
            href="#glossaire"
            aria-label="Glossaire"
            title="Glossaire"
            aria-current={route.view === 'glossaire' ? 'page' : undefined}
          >
            <Icon name="book" />
          </a>
          <a className="icon-btn" href="#/presenter" aria-label="Présenter" title="Présenter">
            <Icon name="present" />
          </a>
          <ThemeMenu />
          <span className="nav__arrows--top">
            <PageStepper view={route.view} go={go} />
            <Arrows prev={prev} next={next} />
          </span>
        </div>
      </div>

      <div className="nav__sub">
        <div className="nav__sub-inner">
          <p className="nav__volet">
            {view.kind === 'glossaire' ? 'Glossaire et sources' : view.kind === 'accueil' ? 'Sommaire' : fr(voletInfo.title.split(' : ')[0])}
          </p>

          <nav className="steps-nav" aria-label={`Fiches : ${voletInfo.title}`}>
            {mark && (
              <span
                className="steps-nav__mark"
                style={{ transform: `translateX(${mark.x}px) scaleX(${mark.w / 100})`, '--tone': view.tone } as React.CSSProperties}
              />
            )}
            <ol ref={stepsRef}>
              {steps.map((s) => (
                <li key={s.id}>
                  <a className="step-link" href={`#${s.id}`} aria-current={s.id === view.id ? 'page' : undefined}>
                    <StepNum v={s} done={visited.has(s.id) && s.id !== view.id} fresh={fresh.has(s.id)} />
                    <span className="step-link__label">{fr(s.short)}</span>
                    {visited.has(s.id) && s.id !== view.id && <span className="visually-hidden"> (déjà vue)</span>}
                  </a>
                </li>
              ))}
            </ol>
          </nav>

          {/* Petit écran : une liste à ouvrir */}
          <div className="pick" ref={pickRef}>
            <button
              type="button"
              className="pick__btn"
              aria-expanded={pick}
              aria-controls="pick-menu"
              onClick={() => setPick((o) => !o)}
            >
              {inSteps ? (
                <>
                  <StepNum v={view} done={false} />
                  <span className="pick__label">{fr(view.short)}</span>
                  <span className="pick__count">
                    {steps.findIndex((s) => s.id === view.id) + 1} sur {steps.length}
                  </span>
                </>
              ) : (
                <span className="pick__label">{view.kind === 'glossaire' ? 'Glossaire' : 'Choisir une fiche'}</span>
              )}
              <Icon name="chevron" />
            </button>
            {pick && (
              <ul className="pick__menu" id="pick-menu" onKeyDown={menuKeys}>
                {VIEWS.filter((v) => v.kind === 'fiche' || v.kind === 'vrai-faux').map((s, i, all) => (
                  <li key={s.id} className={i > 0 && all[i - 1].volet !== s.volet ? 'pick__sep' : undefined}>
                    <a href={`#${s.id}`} aria-current={s.id === view.id ? 'page' : undefined} autoFocus={s.id === view.id}>
                      <StepNum v={s} done={visited.has(s.id) && s.id !== view.id} />
                      <span>
                        <span className="pick__volet">{voletParId[s.volet as VoletId].label}</span>
                        {fr(s.short)}
                      </span>
                    </a>
                  </li>
                ))}
              </ul>
            )}
          </div>

          <PageStepper view={route.view} go={go} />
          <Arrows prev={prev} next={next} />
        </div>
      </div>
      <div className="nav__progress" aria-hidden="true">
        <span ref={barRef} />
      </div>
    </header>
  );
}
