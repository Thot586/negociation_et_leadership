import { useEffect, useLayoutEffect, useRef, useState } from 'react';
import { suisLaBarre } from '../../vendor/socle/barre.js';
import { useTheme, type Theme } from '../hooks/useTheme';
import { fr } from '../lib/text';
import { ETAPES, groupesDuVolet, VIEWS, VOLETS, neighbours, parente, viewById, voletParId, type Route, type View } from '../routes';
import type { VoletId } from '../content/types';
import { Fenetre } from './Fenetre';
import { Gestes } from './Gestes';
import { Icon, type IconName } from './Icon';
import { PageStepper } from './PageStepper';

const THEMES: { id: Theme; label: string; icon: IconName }[] = [
  { id: 'clair', label: 'Clair', icon: 'sun' },
  { id: 'sombre', label: 'Sombre', icon: 'moon' },
  { id: 'auto', label: 'Comme l\'appareil', icon: 'auto' },
];

/** Flèches haut et bas dans un menu ouvert. */
function menuKeys(e: React.KeyboardEvent<HTMLElement>) {
  if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
  const items = [...e.currentTarget.querySelectorAll<HTMLElement>('a, button')];
  const i = items.indexOf(document.activeElement as HTMLElement);
  const n = e.key === 'ArrowDown' ? (i + 1) % items.length : (i - 1 + items.length) % items.length;
  items[n]?.focus();
  e.preventDefault();
}

type ReglageTheme = ReturnType<typeof useTheme>;

function ThemeMenu({ theme, setTheme }: ReglageTheme) {
  const [open, setOpen] = useState(false);
  const current = THEMES.find((t) => t.id === theme) ?? THEMES[0];
  const premier = useRef(theme);
  return (
    <div className="menu">
      <button
        type="button"
        className="lx-touche lx-touche--petite icon-btn"
        aria-haspopup="dialog"
        aria-expanded={open}
        aria-controls="fenetre-theme"
        aria-label={`Thème : ${current.label}. Changer le thème`}
        title={`Thème : ${current.label}`}
        onClick={() => setOpen(true)}
      >
        <span key={current.id} className={current.id === premier.current ? undefined : 'icon-swap'}>
          <Icon name={current.icon} />
        </span>
      </button>
      <Fenetre
        id="fenetre-theme"
        className="fenetre--theme"
        titre="Thème"
        dit="Le thème change les couleurs de la page. « Comme l’appareil » suit ses réglages."
        ouverte={open}
        fermer={() => setOpen(false)}
      >
        <ul className="menu__liste" role="menu" aria-label="Thème" onKeyDown={menuKeys}>
          {THEMES.map((t) => (
            <li key={t.id} role="none">
              <button
                type="button"
                role="menuitemradio"
                aria-checked={theme === t.id}
                className="menu__opt"
                onClick={() => {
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
      </Fenetre>
    </div>
  );
}

/** Choix du thème dans le plan, sur téléphone, où la barre n'a pas la place du bouton. */
function ThemeChoice({ theme, setTheme }: ReglageTheme) {
  return (
    <div className="gplan__theme" role="group" aria-label="Thème">
      {THEMES.map((t) => (
        <button key={t.id} type="button" className="lx-touche lx-touche--petite" aria-pressed={theme === t.id} onClick={() => setTheme(t.id)}>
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
        <a className="lx-touche lx-touche--petite icon-btn icon-btn--framed" href={`#${prev.id}`} aria-label={`Précédent : ${prev.short}`} title={`Précédent : ${prev.short}`}>
          <Icon name="left" />
        </a>
      ) : (
        <span className="lx-touche lx-touche--petite icon-btn icon-btn--framed is-off" aria-hidden="true">
          <Icon name="left" />
        </span>
      )}
      {next ? (
        <a className="lx-touche lx-touche--petite icon-btn icon-btn--framed" href={`#${next.id}`} aria-label={`Suivant : ${next.short}`} title={`Suivant : ${next.short}`}>
          <Icon name="right" />
        </a>
      ) : (
        <span className="lx-touche lx-touche--petite icon-btn icon-btn--framed is-off" aria-hidden="true">
          <Icon name="right" />
        </span>
      )}
    </div>
  );
}

/** Le plan du guide, groupé par partie : Négocier par étape du cycle, En pratique par usage. */
function groupes() {
  return VOLETS.map((v) => ({ volet: v, etapes: groupesDuVolet(v.id) })).filter((g) => g.etapes.length);
}

const etapeDe = (v: View) => ETAPES.find((e) => e.id === v.phase)?.label;

/** Ce que la barre dit de la vue : la partie (et l'étape), le titre court, la place dans la partie. */
function repere(view: View) {
  if (view.kind === 'accueil') return { kicker: 'Accueil', titre: 'Choisir une fiche', compte: '' };
  if (view.kind === 'glossaire' || view.kind === 'sources') return { kicker: 'Ressources', titre: view.title, compte: '' };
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
 * Une seule barre, fine et opaque. Elle reste en haut de l'écran quand le lecteur descend.
 * À gauche, l'accueil et le retour. Au centre, où l'on est, qui ouvre le plan complet. À droite, avancer et les outils.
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
  const [plan, setPlan] = useState(false);
  // Un seul état du thème pour les 2 endroits où il se choisit.
  const reglage = useTheme();

  useEffect(() => setPlan(false), [route.view]);

  // Le socle mesure la barre : --barre-haut, ou la laisse défiler dans une fenêtre très basse.
  useLayoutEffect(() => (navRef.current ? suisLaBarre(navRef.current) : undefined), []);

  // Une ombre sous la barre dès que la page a défilé.
  useEffect(() => {
    const on = () => setScrolled(window.scrollY > 4);
    on();
    window.addEventListener('scroll', on, { passive: true });
    return () => window.removeEventListener('scroll', on);
  }, []);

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
  const { prev, next } = neighbours(route.view);
  const ici = repere(view);
  const plans = groupes();

  return (
    <>
    <header className="nav barre-fixe" ref={navRef} data-scrolled={scrolled}>
      <div className="nav__bar">
        <Gestes accueil={route.view === 'accueil'} retour={parente(route)} />
        <p className="nav__brand">
          <span className="brand-mark">
            <BrandMark />
          </span>
          <span className="nav__brand-text">Négociation et leadership</span>
        </p>

        <div className="where">
          <button
            type="button"
            className="where__btn lx-touche lx-touche--petite"
            aria-haspopup="dialog"
            aria-expanded={plan}
            aria-controls="plan"
            aria-label={`${ici.kicker}, ${ici.titre}${ici.compte ? `, fiche ${ici.compte}` : ''}. Ouvrir le plan du guide`}
            onClick={() => setPlan(true)}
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
        </div>

        <div className="nav__end">
          <PageStepper view={route.view} go={go} />
          <Arrows prev={prev} next={next} />
          <a
            className="lx-touche lx-touche--petite icon-btn nav__tool"
            href="#glossaire"
            aria-label="Glossaire"
            title="Glossaire"
            aria-current={route.view === 'glossaire' ? 'page' : undefined}
          >
            <Icon name="book" />
          </a>
          <a className="lx-touche lx-touche--petite icon-btn nav__tool" href="#/presenter" aria-label="Présenter" title="Présenter">
            <Icon name="present" />
          </a>
          <ThemeMenu {...reglage} />
        </div>
      </div>
      <div className="nav__progress" aria-hidden="true">
        <span ref={barRef} />
      </div>
    </header>
    <Fenetre
      id="plan"
      className="fenetre--plan"
      titre="Plan du guide"
      dit={
        <>
          Le plan mène à chaque fiche du guide.
          <span className="gplan__dit-theme"> Le thème se choisit aussi ici.</span>
        </>
      }
      ouverte={plan}
      fermer={() => setPlan(false)}
    >
      <nav className="gplan" aria-label="Plan du guide" onKeyDown={menuKeys}>
        <div className="gplan__cols">
          {plans.map((g) => (
            <section className="gplan__part" key={g.volet.id} style={{ '--tone': `var(--tone-${g.volet.id})` } as React.CSSProperties}>
              <h3 className="gplan__h">{fr(g.volet.label)}</h3>
              {g.etapes.map((e) => (
                <div className="gplan__etape" key={e.label || g.volet.id}>
                  {e.label && <p className="gplan__etape-t">{fr(e.label)}</p>}
                  <ul>
                    {e.vues.map((s) => (
                      <li key={s.id}>
                        <a href={`#${s.id}`} aria-current={s.id === view.id ? 'page' : undefined}>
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
            Glossaire
          </a>
          <a href="#sources" aria-current={route.view === 'sources' ? 'page' : undefined}>
            <Icon name="book" />
            Sources
          </a>
          <a href="#/presenter">
            <Icon name="present" />
            Présenter
          </a>
          <ThemeChoice {...reglage} />
        </div>
      </nav>
    </Fenetre>
    </>
  );
}
