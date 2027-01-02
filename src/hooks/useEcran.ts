import { useLayoutEffect, type RefObject } from 'react';

// Même méthode que l'accueil de « Décider ensemble » et que le module ecran.js du socle : la page essaie ses
// présentations, de la plus ample à la plus serrée, et garde la première où les choix tiennent dans la hauteur visible.
// Aucun appareil n'est nommé. Les présentations sont écrites dans components.css (data-serre, de 0 à 4).
const NIVEAUX = 5;

export function useEcran(zone: RefObject<HTMLElement | null>, choix: string) {
  // Sans liste de dépendances : le bouton « Reprendre » peut changer la hauteur d'un rendu à l'autre.
  useLayoutEffect(() => {
    const regler = () => {
      const z = zone.current;
      const fin = z?.querySelector(choix);
      if (!z || !fin) return;
      const haut = document.documentElement.clientHeight;
      for (let n = 0; n < NIVEAUX; n++) {
        z.dataset.serre = String(n);
        if (fin.getBoundingClientRect().bottom + scrollY <= haut) return;
      }
      // Rien ne tient, par exemple avec un texte très agrandi : la présentation ample revient, avec toutes ses phrases,
      // et la page défile.
      z.dataset.serre = '0';
    };
    regler();
    window.addEventListener('resize', regler);
    document.fonts.addEventListener('loadingdone', regler);
    return () => {
      window.removeEventListener('resize', regler);
      document.fonts.removeEventListener('loadingdone', regler);
    };
  });
}
