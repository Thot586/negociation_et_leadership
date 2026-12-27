import { SEP } from '../routes';
import { barreHaut } from './paging';

/**
 * Reprendre là où la lecture s'était arrêtée.
 * Seule la dernière position est gardée sur l'appareil : fiche, volets ouverts, passage lu et hauteur de défilement.
 * Aucune donnée personnelle, aucun envoi.
 */
const KEY = 'position';

export type Position = { view: string; y: number; section: string | null; sections: string[] };

export function loadPosition(): Position | null {
  try {
    const p = JSON.parse(localStorage.getItem(KEY) ?? 'null') as Partial<Position> | null;
    if (p && typeof p.view === 'string' && typeof p.y === 'number' && Number.isFinite(p.y)) {
      const prefixe = p.view + SEP;
      const section = typeof p.section === 'string' && p.section.startsWith(prefixe) ? p.section : null;
      const sections = Array.isArray(p.sections)
        ? p.sections.filter(id => typeof id === 'string' && id.startsWith(prefixe))
        : [];
      if (section && !sections.includes(section)) sections.push(section);
      return { view: p.view, y: Math.max(0, p.y), section, sections };
    }
  } catch {
    /* stockage indisponible ou valeur abîmée : pas de position */
  }
  return null;
}

export function savePosition(p: Position) {
  try {
    localStorage.setItem(KEY, JSON.stringify(p));
  } catch {
    /* stockage indisponible : la lecture continue sans mémoire */
  }
}

/** Parmi les volets ouverts, prendre celui dont la plus grande portion est visible. */
export function positionActuelle(view: string): Position {
  const volets = [...document.querySelectorAll<HTMLElement>('main .acc[data-open="true"]')];
  const haut = barreHaut();
  let section: string | null = null;
  let hauteurVisible = 0;
  for (const volet of volets) {
    const r = volet.getBoundingClientRect();
    const hauteur = Math.min(r.bottom, window.innerHeight) - Math.max(r.top, haut);
    if (hauteur > hauteurVisible) {
      section = volet.id;
      hauteurVisible = hauteur;
    }
  }
  return { view, y: Math.round(window.scrollY), section, sections: volets.map(volet => volet.id) };
}

/** Après le repositionnement, reprendre le clavier sur le texte visible. */
export function cibleReprise(volet: HTMLElement | null): HTMLElement | null {
  const selecteur = 'h1, h2, h3, h4, p, li, dt, dd, figcaption';
  const haut = barreHaut();
  const visible = (el: HTMLElement) => {
    const r = el.getBoundingClientRect();
    return r.height > 0 && r.top >= haut && r.bottom <= window.innerHeight;
  };
  const duVolet = [...(volet?.querySelectorAll<HTMLElement>(selecteur) ?? [])].find(visible);
  if (duVolet) return duVolet;
  return [...document.querySelectorAll<HTMLElement>('main :is(' + selecteur + ')')].find(visible) ?? null;
}
