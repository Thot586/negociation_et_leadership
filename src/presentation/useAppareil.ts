import { useCallback, useEffect, useState } from 'react';

/** Empêche la mise en veille de l'écran tant que la présentation est ouverte, si le navigateur le permet. */
export function useWakeLock(actif: boolean) {
  useEffect(() => {
    if (!actif || !('wakeLock' in navigator)) return;
    let verrou: WakeLockSentinel | null = null;
    let fini = false;
    const demander = async () => {
      try {
        verrou = await navigator.wakeLock.request('screen');
        if (fini) void verrou.release();
      } catch {
        /* refusé (batterie faible, page cachée) : la présentation continue */
      }
    };
    const onVisible = () => {
      if (document.visibilityState === 'visible') void demander();
    };
    void demander();
    document.addEventListener('visibilitychange', onVisible);
    return () => {
      fini = true;
      document.removeEventListener('visibilitychange', onVisible);
      void verrou?.release().catch(() => undefined);
    };
  }, [actif]);
}

/** Plein écran de la page entière, pour que les fenêtres de dialogue restent affichées. */
export function usePleinEcran() {
  const [actif, setActif] = useState(() => !!document.fullscreenElement);
  const possible = typeof document.fullscreenEnabled === 'boolean' ? document.fullscreenEnabled : false;
  useEffect(() => {
    const on = () => setActif(!!document.fullscreenElement);
    document.addEventListener('fullscreenchange', on);
    return () => document.removeEventListener('fullscreenchange', on);
  }, []);
  const basculer = useCallback(() => {
    if (!possible) return;
    if (document.fullscreenElement) void document.exitFullscreen().catch(() => undefined);
    else void document.documentElement.requestFullscreen().catch(() => undefined);
  }, [possible]);
  return { actif, possible, basculer };
}

/** Vrai après `ms` sans mouvement : sert à cacher le curseur et les contrôles. */
export function useInactif(ms: number, suspendu: boolean) {
  const [inactif, setInactif] = useState(false);
  useEffect(() => {
    let t = 0;
    const arme = () => {
      setInactif(false);
      window.clearTimeout(t);
      t = window.setTimeout(() => setInactif(true), ms);
    };
    arme();
    const ev = ['pointermove', 'pointerdown', 'keydown', 'touchstart'] as const;
    ev.forEach((e) => window.addEventListener(e, arme, { passive: true }));
    return () => {
      window.clearTimeout(t);
      ev.forEach((e) => window.removeEventListener(e, arme));
    };
  }, [ms]);
  return inactif && !suspendu;
}
