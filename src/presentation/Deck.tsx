import { useCallback, useEffect, useRef, useState } from 'react';
import { Icon } from '../components/Icon';
import { fr } from '../lib/text';
import { Fenetre } from '../components/Fenetre';
import { Gestes } from '../components/Gestes';
import { HASH_COMPOSITION, HASH_ORATEUR, departDe, etapesDe, type PresRoute } from './deck';
import { nomGabarit, notesDe, SlideView, Texte, titreDe } from './Slide';
import { usePresentation } from './usePresentation';
import { useInactif, usePleinEcran, useWakeLock } from './useAppareil';

const saisie = (el: EventTarget | null) =>
  el instanceof HTMLElement && (el.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName));

const AIDE: { action: string; touches: string }[] = [
  { action: 'Diapositive suivante', touches: 'Flèche droite, Page suivante, Espace, Entrée' },
  { action: 'Diapositive précédente', touches: 'Flèche gauche, Page précédente, Maj + Espace' },
  { action: 'Première, dernière', touches: 'Début, Fin' },
  { action: 'Écran noir', touches: 'B ou point' },
  { action: 'Écran blanc', touches: 'W' },
  { action: 'Plein écran', touches: 'F ou F5' },
  { action: 'Vue d’ensemble', touches: 'O ou Échap' },
  { action: 'Vue orateur', touches: 'S' },
  { action: 'Aller à une diapositive', touches: 'G, un numéro, puis Entrée' },
  { action: 'Notes', touches: 'N' },
  { action: 'Lancer ou arrêter la vidéo', touches: 'P' },
  { action: 'Cette aide', touches: '?' },
];

const NOMS_TOUCHES: Record<string, string> = {
  PageDown: 'Page suivante',
  PageUp: 'Page précédente',
  ArrowRight: 'Flèche droite',
  ArrowLeft: 'Flèche gauche',
  ArrowUp: 'Flèche haut',
  ArrowDown: 'Flèche bas',
  Enter: 'Entrée',
  Escape: 'Échap',
  ' ': 'Espace',
  Home: 'Début',
  End: 'Fin',
};

/** Vue d'ensemble et aide : la fenêtre du guide. Son contenu n'existe que quand elle est ouverte. */
function Panneau({ id, ouvert, fermer, titre, dit, children, className = '' }: { id: string; ouvert: boolean; fermer: () => void; titre: string; dit?: string; children: React.ReactNode; className?: string }) {
  return (
    <Fenetre id={id} titre={titre} dit={dit} ouverte={ouvert} fermer={fermer} className={`panneau ${className}`}>
      {ouvert && children}
    </Fenetre>
  );
}

export function Deck({ route }: { route: Extract<PresRoute, { kind: 'deck' }> }) {
  const [depart] = useState(() => {
    const d = departDe(route);
    return { seance: d.seance, key: d.key, etape: route.etape, seul: d.seul };
  });
  const p = usePresentation(depart, true);
  const { deck, idx, slide, etape, voile, sens } = p;
  const total = deck.length;

  const [notes, setNotes] = useState(false);
  const [vue, setVue] = useState(false);
  const [aide, setAide] = useState(false);
  const [aller, setAller] = useState<string | null>(null);
  const [derniere, setDerniere] = useState('');
  const pe = usePleinEcran();
  const inactif = useInactif(2500, vue || aide);
  const fine = typeof window !== 'undefined' && window.matchMedia('(pointer: fine)').matches;
  useWakeLock(true);

  const scene = useRef<HTMLDivElement>(null);
  const orateur = useRef<Window | null>(null);

  // Titre de l'onglet et focus sur le titre de la diapositive : le lecteur d'écran l'annonce, les touches restent à la page.
  useEffect(() => {
    const avant = document.title;
    return () => {
      document.title = avant;
    };
  }, []);
  useEffect(() => {
    if (!slide) return;
    document.title = `${titreDe(slide)} · Présentation`;
    if (!document.querySelector('dialog[open]')) scene.current?.querySelector<HTMLElement>('.slide__title')?.focus({ preventScroll: true });
  }, [slide?.key]); // eslint-disable-line react-hooks/exhaustive-deps

  const ouvrirOrateur = useCallback(() => {
    const url = `${location.pathname}${location.search}${HASH_ORATEUR}`;
    const w = window.open(url, 'orateur-nl', 'popup=yes,width=1180,height=760');
    if (w) {
      orateur.current = w;
      w.focus();
    }
  }, []);

  const lecture = useCallback(() => {
    const v = scene.current?.querySelector('video');
    if (!v) return;
    if (v.paused) void v.play().catch(() => undefined);
    else v.pause();
  }, []);

  // Dernier appui de touche, pour l'aide : utile pour savoir ce que la télécommande envoie.
  const dernierTemps = useRef(0);
  const refs = useRef({ p, notes, vue, aide, aller, pe, ouvrirOrateur, lecture });
  refs.current = { p, notes, vue, aide, aller, pe, ouvrirOrateur, lecture };

  useEffect(() => {
    let tempoAller = 0;
    const onKey = (e: KeyboardEvent) => {
      const r = refs.current;
      if (r.aide) setDerniere(`${NOMS_TOUCHES[e.key] ?? e.key} (${e.key === ' ' ? 'Espace' : e.key})`);
      if (e.defaultPrevented || e.ctrlKey || e.altKey || e.metaKey || saisie(e.target)) return;
      const t = e.target instanceof Element ? e.target : null;
      // Dans la vidéo, ses propres touches ; sur un bouton ou un lien, Entrée et Espace font leur travail natif.
      if (t?.closest('video') || document.fullscreenElement?.matches('video')) return;
      const surContrôle = !!t?.closest('a, button, summary, [role="button"]');
      const k = e.key;
      const bas = k.length === 1 ? k.toLowerCase() : k;
      const dialogue = r.vue || r.aide;

      // Un panneau ouvert : seules les touches qui le basculent comptent, Échap le ferme (dialogue natif).
      if (dialogue) {
        if (bas === 'o' && r.vue) setVue(false);
        else if (k === '?' && r.aide) setAide(false);
        return;
      }
      if (e.repeat && !['ArrowRight', 'ArrowLeft', 'PageDown', 'PageUp'].includes(k)) return;

      // Aller à : G puis des chiffres, Entrée pour valider.
      if (r.aller !== null) {
        // Le clavier français donne un chiffre avec Maj : on lit la touche physique.
        const chiffre = /^(?:Digit|Numpad)(\d)$/.exec(e.code)?.[1];
        if (chiffre !== undefined) {
          e.preventDefault();
          setAller((r.aller + chiffre).slice(0, 3));
          window.clearTimeout(tempoAller);
          tempoAller = window.setTimeout(() => {
            const n = refs.current.aller;
            if (n) refs.current.p.aller(Number.parseInt(n, 10) - 1);
            setAller(null);
          }, 1800);
          return;
        }
        if (k === 'Enter' || k === 'Escape' || k === 'Backspace') {
          e.preventDefault();
          window.clearTimeout(tempoAller);
          if (k === 'Enter' && r.aller) r.p.aller(Number.parseInt(r.aller, 10) - 1);
          if (k === 'Backspace' && r.aller.length > 1) {
            setAller(r.aller.slice(0, -1));
            return;
          }
          setAller(null);
          return;
        }
        setAller(null);
      }

      const nav = (fn: () => void) => {
        e.preventDefault();
        // Anti-rebond : certaines télécommandes envoient la touche deux fois.
        const now = performance.now();
        if (now - dernierTemps.current < 120) return;
        dernierTemps.current = now;
        fn();
      };

      const parcourir = (sens: 1 | -1) => {
        const cadre = scene.current?.querySelector<HTMLElement>('.slide__in');
        const diapo = r.p.slide;
        if (!r.p.voile && cadre && diapo && (sens < 0 || r.p.etape >= etapesDe(diapo))) {
          const pas = Math.max(32, cadre.clientHeight - 40);
          const bas = cadre.scrollHeight - cadre.clientHeight;
          const cible = Math.max(0, Math.min(bas, cadre.scrollTop + sens * pas));
          if (Math.abs(cible - cadre.scrollTop) > 1) {
            cadre.scrollTop = cible;
            return;
          }
        }
        if (sens > 0) r.p.suivant();
        else r.p.precedent();
      };

      switch (bas) {
        case 'ArrowRight':
        case 'ArrowDown':
        case 'PageDown':
          return nav(() => parcourir(1));
        case 'ArrowLeft':
        case 'ArrowUp':
        case 'PageUp':
          return nav(() => parcourir(-1));
        case ' ':
          if (surContrôle) return;
          return nav(() => parcourir(e.shiftKey ? -1 : 1));
        case 'Enter':
          if (surContrôle) return;
          return nav(() => parcourir(1));
        case 'Home':
          e.preventDefault();
          return r.p.premier();
        case 'End':
          e.preventDefault();
          return r.p.dernier();
        case 'b':
        case '.':
          e.preventDefault();
          return r.p.basculerVoile('noir');
        case 'w':
          e.preventDefault();
          return r.p.basculerVoile('blanc');
        case 'f':
        case 'F5':
          e.preventDefault();
          return r.pe.basculer();
        case 'o':
        case 'Escape':
          e.preventDefault();
          return setVue(true);
        case 's':
          e.preventDefault();
          return r.ouvrirOrateur();
        case 'n':
          e.preventDefault();
          return setNotes(!r.notes);
        case 'p':
          e.preventDefault();
          return r.lecture();
        case 'g':
          e.preventDefault();
          return setAller('');
        case '?':
        case 'h':
          e.preventDefault();
          return setAide(true);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => {
      window.removeEventListener('keydown', onKey);
      window.clearTimeout(tempoAller);
    };
  }, []);

  // Glissement horizontal au doigt, en plus des boutons.
  const doigt = useRef<{ x: number; y: number } | null>(null);
  const onDown = (e: React.PointerEvent) => {
    doigt.current = e.pointerType === 'touch' ? { x: e.clientX, y: e.clientY } : null;
  };
  const onUp = (e: React.PointerEvent) => {
    const d = doigt.current;
    doigt.current = null;
    if (!d) return;
    const dx = e.clientX - d.x;
    if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(e.clientY - d.y) * 1.5) (dx < 0 ? p.suivant : p.precedent)();
  };

  const clic = (fn: () => void) => (e: React.MouseEvent<HTMLElement>) => {
    // Après un clic à la souris, le focus revient à la diapositive : Espace et Entrée continuent d'avancer.
    if (e.detail > 0) e.currentTarget.blur();
    fn();
  };

  if (!slide) {
    return (
      <main className="pres pres--vide">
        <div className="pres__gestes pres__gestes--coin">
          <Gestes retour={HASH_COMPOSITION} />
        </div>
        <h1>Aucune diapositive</h1>
        <p>Cette fiche n’a pas encore de diapositives.</p>
        <a className="lx-touche lx-touche--pleine" href={HASH_COMPOSITION}>
          Choisir des fiches
        </a>
      </main>
    );
  }

  const progress = total > 1 ? (idx + 1) / total : 1;
  const premiere = idx === 0 && etape === 0;
  const derniereDiapo = idx === total - 1 && etape >= (slide.kind === 'diapo' ? (slide.diapo.etapes ?? 0) : 0);
  const cacher = inactif && fine && pe.actif;
  const touche = notes ? notesDe(slide) : '';

  return (
    <div className="pres" style={{ '--ton': slide.module.ton } as React.CSSProperties} data-idle={cacher} data-notes={notes} data-fs={pe.actif} onPointerDown={onDown} onPointerUp={onUp}>
      <h1 className="visually-hidden">Présentation : {slide.fiche.titre}</h1>

      <div className="pres__info">
        <div className="pres__gestes">
          <Gestes retour={HASH_COMPOSITION} />
        </div>
        <p className="pres__where">
          <span className="pres__part">{fr(slide.module.titre)}</span>
          <span className="pres__sep" aria-hidden="true">
            ·
          </span>
          <span className="pres__fiche">{fr(slide.fiche.court)}</span>
        </p>
        <p className="pres__count" aria-label={`Diapositive ${idx + 1} sur ${total}`}>
          <strong>{idx + 1}</strong>
          <span aria-hidden="true"> / {total}</span>
        </p>
      </div>

      <div className="pres__main">
        <div className="pres__stage lx-carte lx-carte--grande" ref={scene} aria-hidden={voile ? true : undefined}>
          <SlideView key={slide.key} slide={slide} etape={etape} sens={sens} numero={idx + 1} total={total} animer />
        </div>
        {notes && (
          <aside className="pres__notes lx-creux" aria-label="Notes de l’orateur">
            <p>
              <Texte s={touche} />
            </p>
          </aside>
        )}
      </div>

      <div className="pres__ctl" role="toolbar" aria-label="Commandes de la présentation">
        <button type="button" className="lx-touche lx-touche--petite pbtn" onClick={clic(p.precedent)} disabled={premiere} aria-label="Précédent" title="Précédent">
          <Icon name="left" />
        </button>
        <button type="button" className="lx-touche lx-touche--pleine pbtn pbtn--main" onClick={clic(p.suivant)} disabled={derniereDiapo} aria-label="Suivant" title="Suivant">
          <Icon name="right" />
        </button>
        <span className="pres__gap" aria-hidden="true" />
        <button type="button" className="lx-touche lx-touche--petite pbtn" onClick={clic(() => setVue(true))} aria-label="Vue d’ensemble" title="Vue d’ensemble">
          <Icon name="grid" />
        </button>
        <button type="button" className="lx-touche lx-touche--petite pbtn" aria-pressed={notes} onClick={clic(() => setNotes(!notes))} aria-label="Notes" title="Notes">
          <Icon name="speech" />
        </button>
        {fine && (
          <button type="button" className="lx-touche lx-touche--petite pbtn pbtn--large" onClick={clic(ouvrirOrateur)} aria-label="Vue orateur dans une autre fenêtre" title="Vue orateur">
            <Icon name="present" />
          </button>
        )}
        {pe.possible && (
          <button type="button" className="lx-touche lx-touche--petite pbtn" aria-pressed={pe.actif} onClick={clic(pe.basculer)} aria-label="Plein écran" title="Plein écran">
            <Icon name={pe.actif ? 'collapse' : 'expand'} />
          </button>
        )}
        <button type="button" className="lx-touche lx-touche--petite pbtn pbtn--txt" onClick={clic(() => setAide(true))} aria-label="Aide des touches" title="Aide des touches">
          ?
        </button>
      </div>

      <div className="pres__bar" aria-hidden="true">
        <span style={{ transform: `scaleX(${progress})` }} />
      </div>

      {aller !== null && (
        <p className="pres__goto" role="status">
          Aller à la diapositive <strong>{aller || '…'}</strong>
        </p>
      )}
      <p className="visually-hidden" role="status">
        {voile === 'noir' ? 'Écran noir' : voile === 'blanc' ? 'Écran blanc' : ''}
      </p>
      {voile && <div className={`pres__voile pres__voile--${voile}`} onClick={p.leverVoile} />}

      <Panneau
        id="fenetre-ensemble"
        ouvert={vue}
        fermer={() => setVue(false)}
        titre="Vue d’ensemble"
        dit="Toutes les diapositives de la séance, par fiche. En choisir une l’affiche."
        className="panneau--large"
      >
        <Ensemble p={p} fermer={() => setVue(false)} />
      </Panneau>
      <Panneau id="fenetre-aide" ouvert={aide} fermer={() => setAide(false)} titre="Aide des touches">
        <dl className="aide">
          {AIDE.map((l) => (
            <div key={l.action}>
              <dt>{fr(l.action)}</dt>
              <dd>{fr(l.touches)}</dd>
            </div>
          ))}
        </dl>
        <p className="aide__tel">Les télécommandes envoient Page suivante et Page précédente.</p>
        <p className="aide__test">
          Dernière touche reçue : <strong>{derniere || 'aucune'}</strong>
        </p>
      </Panneau>
    </div>
  );
}

/** Toutes les diapositives, par fiche. Un clic ou Entrée mène à la diapositive. */
export function Ensemble({ p, fermer }: { p: ReturnType<typeof usePresentation>; fermer: () => void }) {
  const cour = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    cour.current?.focus({ preventScroll: true });
    cour.current?.scrollIntoView({ block: 'center' });
  }, []);
  const groupes: { fiche: string; module: string; items: { i: number }[] }[] = [];
  p.deck.forEach((s, i) => {
    const nom = s.fiche.court;
    const g = groupes[groupes.length - 1];
    const cle = s.fiche.id;
    if (g && g.fiche === cle) g.items.push({ i });
    else groupes.push({ fiche: cle, module: nom, items: [{ i }] });
  });
  return (
    <div className="ens">
      {groupes.map((g) => (
        <section key={g.fiche} className="ens__groupe">
          <h3>{fr(g.module)}</h3>
          <ul>
            {g.items.map(({ i }) => {
              const s = p.deck[i];
              const ici = i === p.idx;
              return (
                <li key={s.key}>
                  <button
                    type="button"
                    ref={ici ? cour : undefined}
                    className="ens__carte lx-carte lx-carte--touche"
                    aria-current={ici ? 'true' : undefined}
                    style={{ '--ton': s.module.ton } as React.CSSProperties}
                    onClick={() => {
                      p.aller(i);
                      fermer();
                    }}
                  >
                    <span className="ens__n">{i + 1}</span>
                    <span className="ens__t">{fr(titreDe(s))}</span>
                    <span className="ens__g">{nomGabarit(s)}</span>
                  </button>
                </li>
              );
            })}
          </ul>
        </section>
      ))}
    </div>
  );
}
