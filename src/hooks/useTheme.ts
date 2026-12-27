import { useCallback, useEffect, useState } from 'react';

export type Theme = 'auto' | 'clair' | 'sombre';

const KEY = 'theme';

/** Valeur écrite sur <html> : celle que lisent le socle et la feuille du guide. */
const ATTRIBUT: Record<Theme, string> = { clair: 'light', sombre: 'dark', auto: 'auto' };

/** Clair par défaut ; sombre ou automatique seulement si le lecteur l'a choisi. */
function read(): Theme {
  try {
    const t = localStorage.getItem(KEY);
    return t === 'sombre' || t === 'auto' ? t : 'clair';
  } catch {
    return 'clair';
  }
}

/** Thème Clair (par défaut) / Sombre / Automatique, avec un fondu court au changement. */
export function useTheme() {
  const [theme, setThemeState] = useState<Theme>(read);

  useEffect(() => {
    const root = document.documentElement;
    root.dataset.theme = ATTRIBUT[theme];
  }, [theme]);

  const setTheme = useCallback((t: Theme) => {
    const root = document.documentElement;
    if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      root.classList.add('theme-fade');
      window.setTimeout(() => root.classList.remove('theme-fade'), 320);
    }
    setThemeState(t);
    try {
      if (t === 'clair') localStorage.removeItem(KEY);
      else localStorage.setItem(KEY, t);
    } catch {
      /* stockage indisponible : le choix vaut pour la visite */
    }
  }, []);

  return { theme, setTheme };
}
