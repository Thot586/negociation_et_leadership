import { useEffect, useState } from 'react';

/**
 * Dessins au feutre de src/art/, insérés dans la page pour suivre le thème (jetons --d-ink, --p-*).
 * Chaque dessin est chargé à part, seulement quand on l'affiche.
 * Il peut avoir une version haute (`nom.haut.svg`) pour les conteneurs étroits :
 * le conteneur choisit la version par une requête de conteneur, sans script.
 */
const DESSINS = import.meta.glob('../art/*.svg', { query: '?raw', import: 'default' }) as Record<
  string,
  () => Promise<string>
>;

const chemin = (nom: string) => `../art/${nom}.svg`;

/** Nom d'un dessin à partir d'un chemin de contenu (`art/boucle-ecoute.svg`), ou undefined. */
export function nomDessin(src: string): string | undefined {
  const m = /^art\/([\w-]+)\.svg$/.exec(src);
  return m && DESSINS[chemin(m[1])] ? m[1] : undefined;
}

function useSvg(nom: string): string | undefined {
  const [svg, setSvg] = useState<string>();
  useEffect(() => {
    let actif = true;
    const charger = DESSINS[chemin(nom)];
    if (charger) void charger().then((s) => actif && setSvg(s));
    return () => {
      actif = false;
    };
  }, [nom]);
  return svg;
}

export function Art({ nom, className = '' }: { nom: string; className?: string }) {
  const aHaut = !!DESSINS[chemin(`${nom}.haut`)];
  const large = useSvg(nom);
  const haut = useSvg(aHaut ? `${nom}.haut` : nom);
  return (
    <div className={`art${aHaut ? ' art--2' : ''} ${className}`.trim()} aria-busy={!large}>
      {large ? <div className="art__large" dangerouslySetInnerHTML={{ __html: large }} /> : <div className="art__attente" />}
      {aHaut && haut && <div className="art__haut" dangerouslySetInnerHTML={{ __html: haut }} />}
    </div>
  );
}
