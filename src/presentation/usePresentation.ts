import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { buildDeck, chargerReprise, etapesDe, garderReprise, hashDeck, type DiapoDeck } from './deck';

export type Voile = 'noir' | 'blanc' | null;
export type Sens = 'avant' | 'arriere';

type Etat = { seance: string[]; key: string; etape: number; voile: Voile; sens: Sens };

/** Ce qui circule entre la fenêtre du public et la vue orateur : jamais d'objet, seulement des identifiants. */
type Message =
  | { t: 'bonjour' }
  | { t: 'etat'; seance: string[]; key: string; etape: number; voile: Voile; seul: boolean };

const CANAL = 'nl-presentation';

export type Depart = { seance: string[]; key: string | null; etape?: number; seul: boolean };

/**
 * État de la présentation : séance, diapositive, étape de révélation, écran noir ou blanc.
 * Partagé entre les deux fenêtres par BroadcastChannel, dans les deux sens.
 * Aucun minuteur, aucune durée.
 */
export function usePresentation(depart: Depart, memoriser: boolean) {
  const [seul, setSeul] = useState(depart.seul);
  const [st, setSt] = useState<Etat>(() => {
    const deck = buildDeck(depart.seance);
    return { seance: depart.seance, key: depart.key ?? deck[0]?.key ?? '', etape: depart.etape ?? 0, voile: null, sens: 'avant' };
  });
  const deck = useMemo(() => buildDeck(st.seance), [st.seance]);
  const trouve = deck.findIndex((s) => s.key === st.key);
  const idx = Math.max(0, trouve);
  const slide: DiapoDeck | undefined = deck[idx];
  const max = slide ? etapesDe(slide) : 0;
  const etape = Math.min(st.etape, max);

  const deckRef = useRef(deck);
  deckRef.current = deck;
  const stRef = useRef(st);
  stRef.current = st;
  const seulRef = useRef(seul);
  seulRef.current = seul;
  const canal = useRef<BroadcastChannel | null>(null);

  const emettre = useCallback(() => {
    const s = stRef.current;
    canal.current?.postMessage({ t: 'etat', seance: s.seance, key: s.key, etape: s.etape, voile: s.voile, seul: seulRef.current } satisfies Message);
  }, []);

  // Écoute et envoi.
  useEffect(() => {
    if (typeof BroadcastChannel === 'undefined') return;
    const c = new BroadcastChannel(CANAL);
    canal.current = c;
    c.onmessage = (e: MessageEvent<Message>) => {
      const m = e.data;
      if (m.t === 'bonjour') {
        emettre();
      } else if (m.t === 'etat') {
        const o = stRef.current;
        const pareil = m.key === o.key && m.etape === o.etape && m.voile === o.voile && m.seance.join() === o.seance.join();
        if (pareil) return;
        setSeul(m.seul);
        setSt((o) => {
          const cle = buildDeck(m.seance).some((s) => s.key === m.key) ? m.key : o.key;
          const ordre = buildDeck(m.seance).findIndex((s) => s.key === cle) >= buildDeck(o.seance).findIndex((s) => s.key === o.key);
          return { seance: m.seance, key: cle, etape: m.etape, voile: m.voile, sens: ordre ? 'avant' : 'arriere' };
        });
      }
    };
    c.postMessage({ t: 'bonjour' } satisfies Message);
    return () => {
      c.close();
      canal.current = null;
    };
  }, [emettre]);

  // Chaque changement est annoncé à l'autre fenêtre. Un état identique à celui reçu n'est pas rejoué : pas de boucle.
  useEffect(() => {
    emettre();
    if (memoriser && st.key) garderReprise({ seance: st.seance, key: st.key, etape: st.etape, seul: seulRef.current });
    if (memoriser && st.key) history.replaceState(history.state, '', hashDeck(st.key, st.etape, seulRef.current));
  }, [st.seance, st.key, st.etape, st.voile, memoriser, emettre]);

  const suivant = useCallback(() => {
    setSt((o) => {
      const d = deckRef.current;
      const i = Math.max(0, d.findIndex((s) => s.key === o.key));
      const m = d[i] ? etapesDe(d[i]) : 0;
      if (o.voile) return { ...o, voile: null };
      if (o.etape < m) return { ...o, etape: o.etape + 1, sens: 'avant' };
      if (i < d.length - 1) return { ...o, key: d[i + 1].key, etape: 0, sens: 'avant' };
      return o;
    });
  }, []);

  const precedent = useCallback(() => {
    setSt((o) => {
      const d = deckRef.current;
      const i = Math.max(0, d.findIndex((s) => s.key === o.key));
      if (o.voile) return { ...o, voile: null };
      if (o.etape > 0) return { ...o, etape: o.etape - 1, sens: 'arriere' };
      if (i > 0) return { ...o, key: d[i - 1].key, etape: etapesDe(d[i - 1]), sens: 'arriere' };
      return o;
    });
  }, []);

  const aller = useCallback((i: number) => {
    setSt((o) => {
      const d = deckRef.current;
      const j = Math.min(Math.max(0, i), d.length - 1);
      if (!d[j]) return o;
      const cur = Math.max(0, d.findIndex((s) => s.key === o.key));
      return { ...o, key: d[j].key, etape: 0, voile: null, sens: j >= cur ? 'avant' : 'arriere' };
    });
  }, []);

  const basculerVoile = useCallback((v: Exclude<Voile, null>) => setSt((o) => ({ ...o, voile: o.voile === v ? null : v })), []);
  const leverVoile = useCallback(() => setSt((o) => (o.voile ? { ...o, voile: null } : o)), []);

  return {
    deck,
    idx,
    slide,
    etape,
    voile: st.voile,
    sens: st.sens,
    seul,
    seance: st.seance,
    suivant,
    precedent,
    aller,
    premier: () => aller(0),
    dernier: () => aller(deckRef.current.length - 1),
    basculerVoile,
    leverVoile,
  };
}

export type Presentation = ReturnType<typeof usePresentation>;

/** Départ de la vue orateur : la dernière position gardée sur l'appareil. */
export function departOrateur(): Depart {
  const r = chargerReprise();
  return r ? { seance: r.seance, key: r.key, etape: r.etape, seul: r.seul } : { seance: [], key: null, seul: false };
}
