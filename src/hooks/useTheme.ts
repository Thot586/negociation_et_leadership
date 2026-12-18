import { useCallback, useEffect, useState } from 'react';

export type Theme = 'auto' | 'clair' | 'sombre';

const KEY = 'theme';

function read(): Theme {
  try {
    const t = localStorage.getItem(KEY);
    return t === 'clair' || t === 'sombre' ? t : 'auto';
  } catch {
    return 'auto';
  }
}

/** Thème Automatique / Clair / Sombre, avec un fondu court au changement. */
export function useTheme() {
  const [theme, setThemeState] = useState<Theme>(read);

  useEffect(() => {
    const root = document.documentElement;
    if (theme === 'auto') delete root.dataset.theme;
    else root.dataset.theme = theme;
  }, [theme]);

  const setTheme = useCallback((t: Theme) => {
    const root = document.documentElement;
    if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      root.classList.add('theme-fade');
      window.setTimeout(() => root.classList.remove('theme-fade'), 320);
    }
    setThemeState(t);
    try {
      if (t === 'auto') localStorage.removeItem(KEY);
      else localStorage.setItem(KEY, t);
    } catch {
      /* stockage indisponible : le choix vaut pour la visite */
    }
  }, []);

  return { theme, setTheme };
}
