/**
 * Reprendre là où la lecture s'était arrêtée.
 * Seule la dernière position est gardée sur l'appareil : fiche, sous-partie ouverte, hauteur de défilement.
 * Aucune donnée personnelle, aucun envoi.
 */
const KEY = 'position';

export type Position = { view: string; y: number; section: string | null };

export function loadPosition(): Position | null {
  try {
    const p = JSON.parse(localStorage.getItem(KEY) ?? 'null') as Partial<Position> | null;
    if (p && typeof p.view === 'string' && typeof p.y === 'number') {
      return { view: p.view, y: Math.max(0, p.y), section: typeof p.section === 'string' ? p.section : null };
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

/** Sous-partie ouverte en ce moment, pour la rouvrir à la reprise. */
export function openSectionId(): string | null {
  return document.querySelector('.acc[data-open="true"]')?.id ?? null;
}
