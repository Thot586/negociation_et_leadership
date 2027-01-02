import { useRef } from 'react';
import { useEcran } from '../hooks/useEcran';
import { fr } from '../lib/text';
import type { Position } from '../lib/resume';
import { ETAPES, VIEWS, VOLETS, groupesDuVolet, viewById, type View } from '../routes';
import type { VoletId } from '../content/types';
import { Icon } from './Icon';

/** Quatre entrées, une par besoin : le lecteur choisit ce qu'il vient faire, pas une partie du sommaire. */
const PORTES: { volet: VoletId; kicker: string; titre: string; texte: string; court: string; href: string }[] = [
  {
    volet: 'socle',
    kicker: 'Socle',
    titre: 'Les bases',
    texte: 'Le stress, l’écoute, les émotions. Elles servent dans toute discussion.',
    court: 'Stress, écoute, émotions.',
    href: '#posture-de-depart',
  },
  {
    volet: 'negociation',
    kicker: 'Négocier',
    titre: 'Préparer une discussion qui compte',
    texte: 'Avant, pendant, après : les gestes de chaque étape.',
    court: 'Avant, pendant, après.',
    href: '#mon-etat-et-mon-but',
  },
  {
    volet: 'leadership',
    kicker: 'Diriger',
    titre: 'Diriger une équipe',
    texte: 'Faire parler, faire un retour, décider, déléguer.',
    court: 'Retour, décisions, délégation.',
    href: '#securite-psychologique',
  },
  {
    volet: 'pratique',
    kicker: 'Mon profil',
    titre: 'Faire le point sur moi',
    texte: 'Dix questions, puis deux ou trois fiches pour commencer.',
    court: 'Dix questions.',
    href: '#s-entrainer-et-progresser--mon-profil',
  },
];

/** Situations précises : un accès direct aux fiches de contexte. */
const SITUATIONS: { id: string; label: string }[] = [
  { id: 'avec-les-patients', label: 'Avec un patient' },
  { id: 'equipe-de-soins', label: 'En équipe de soins' },
  { id: 'en-famille', label: 'En famille' },
  { id: 'jeune-entreprise', label: 'Dans une jeune entreprise' },
  { id: 'entre-cultures', label: 'Entre cultures' },
];

function Num({ v, vu }: { v: View; vu: boolean }) {
  return (
    <span className="step-num" style={{ '--tone': v.tone } as React.CSSProperties}>
      {v.kind === 'vrai-faux' ? '?' : v.num}
      {vu && (
        <span className="step-num__done">
          <Icon name="check" />
        </span>
      )}
    </span>
  );
}

function Lien({ v, vu }: { v: View; vu: boolean }) {
  return (
    <a className="som__a" href={`#${v.id}`} style={{ '--tone': v.tone } as React.CSSProperties}>
      <Num v={v} vu={vu} />
      <span>{fr(v.short)}</span>
      {vu && <span className="visually-hidden"> (déjà vue)</span>}
    </a>
  );
}

/** Accueil : le guide en une phrase, quatre entrées par besoin, le cycle de négociation en carte, puis tout le plan. */
export function Accueil({
  visited,
  reprise,
  go,
}: {
  visited: Set<string>;
  reprise: Position | null;
  go: (hash: string, opts?: { lecture?: Position }) => void;
}) {
  const vue = reprise ? viewById[reprise.view] : undefined;
  const negocier = VIEWS.filter((x) => x.volet === 'negociation' && x.kind === 'fiche');
  const zone = useRef<HTMLElement>(null);
  useEcran(zone, '.portes');
  const phrase = fr('Des gestes simples pour négocier et diriger au quotidien. Chacun dit sur quelles études il s’appuie.');
  return (
    <article className="view home" aria-labelledby="view-title" ref={zone}>
      <header className="home__head">
        <h1 id="view-title" tabIndex={-1} className="home__title">
          Négociation et leadership
        </h1>
        <p className="home__sub">{phrase}</p>
        {reprise && (vue?.kind === 'fiche' || vue?.kind === 'vrai-faux') && (
          <a
            className="resume lx-touche lx-touche--pleine"
            href={`#${reprise.section ?? vue.id}`}
            onClick={(e) => {
              e.preventDefault();
              go(`#${reprise.section ?? vue.id}`, { lecture: reprise });
            }}
          >
            <Icon name="next" />
            <span>{fr(`Reprendre : ${vue.title}`)}</span>
          </a>
        )}
      </header>

      <section className="portes" aria-labelledby="portes-t">
        <h2 id="portes-t" className="home__h2">
          {fr('Par où commencer ?')}
        </h2>
        <ul className="portes__list">
          {PORTES.map((p) => (
            <li key={p.href}>
              <a className="porte lx-carte lx-carte--touche" href={p.href} style={{ '--tone': `var(--tone-${p.volet})` } as React.CSSProperties}>
                <span className="porte__k">{fr(p.kicker)}</span>
                <span className="porte__t">{fr(p.titre)}</span>
                <span className="porte__x">{fr(p.texte)}</span>
                <span className="porte__c">{fr(p.court)}</span>
                <span className="porte__go" aria-hidden="true">
                  <Icon name="next" />
                </span>
              </a>
            </li>
          ))}
        </ul>
        <div className="situations">
          <p className="situations__t">{fr('Une situation précise :')}</p>
          <ul className="situations__list">
            {SITUATIONS.filter((s) => viewById[s.id]).map((s) => (
              <li key={s.id}>
                <a className="lx-touche lx-touche--petite chip" href={`#${s.id}`}>
                  {fr(s.label)}
                </a>
              </li>
            ))}
          </ul>
        </div>
      </section>

      {/* Une fenêtre basse montre cette copie, sous les choix, à la place de celle du titre. Une seule est affichée. */}
      <p className="home__sub home__sub--bas">{phrase}</p>

      <section className="cycle" aria-labelledby="cycle-t" style={{ '--tone': 'var(--tone-negociation)' } as React.CSSProperties}>
        <h2 id="cycle-t" className="home__h2">
          {fr('Négocier, étape par étape')}
        </h2>
        <ol className="cycle__steps">
          {ETAPES.map((e, i) => {
            const vues = negocier.filter((x) => x.phase === e.id);
            if (!vues.length) return null;
            return (
              <li className="cycle__step" key={e.id}>
                <p className="cycle__h">
                  <span className="cycle__n" aria-hidden="true">
                    {i + 1}
                  </span>
                  {fr(e.label)}
                </p>
                <ul className="cycle__fiches">
                  {vues.map((v) => (
                    <li key={v.id}>
                      <Lien v={v} vu={visited.has(v.id)} />
                    </li>
                  ))}
                </ul>
              </li>
            );
          })}
        </ol>
      </section>

      <section className="som" aria-labelledby="som-t">
        <h2 id="som-t" className="home__h2">
          {fr('Toutes les fiches')}
        </h2>
        <div className="som__cols">
          {VOLETS.map((v) => {
            // Négocier est déjà détaillé par étape juste au-dessus : ici, sa liste reste d'un seul tenant.
            const groupes = v.id === 'negociation' ? [{ label: '', vues: VIEWS.filter((x) => x.volet === v.id) }] : groupesDuVolet(v.id);
            return (
              <section className="som__part" key={v.id} style={{ '--tone': `var(--tone-${v.id})` } as React.CSSProperties}>
                <h3 className="som__h">{fr(v.label)}</h3>
                <p className="som__d">{fr(v.desc)}</p>
                {groupes.map((g) => (
                  <div key={g.label}>
                    {g.label && <h4 className="som__g">{fr(g.label)}</h4>}
                    <ul>
                      {g.vues.map((x) => (
                        <li key={x.id}>
                          <Lien v={x} vu={visited.has(x.id)} />
                        </li>
                      ))}
                    </ul>
                  </div>
                ))}
              </section>
            );
          })}
        </div>
        <p className="som__annexes">
          <a className="som__gloss" href="#glossaire">
            <Icon name="book" />
            <span>Glossaire</span>
          </a>
          <a className="som__gloss" href="#sources">
            <Icon name="book" />
            <span>Sources</span>
          </a>
        </p>
      </section>
    </article>
  );
}
