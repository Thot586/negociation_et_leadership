/**
 * Dessins au feutre de src/art/, insérés dans la page pour suivre le thème (jetons --d-ink, --p-*).
 * Chaque dessin peut avoir une version haute (`nom.haut.svg`) pour les conteneurs étroits :
 * le conteneur choisit la version par une requête de conteneur, sans script.
 */
const DESSINS = import.meta.glob('../art/*.svg', { query: '?raw', import: 'default', eager: true }) as Record<
  string,
  string
>;

function dessin(nom: string): string | undefined {
  return DESSINS[`../art/${nom}.svg`];
}

/** Nom d'un dessin à partir d'un chemin de contenu (`art/boucle-ecoute.svg`), ou undefined. */
export function nomDessin(src: string): string | undefined {
  const m = /^art\/([\w-]+)\.svg$/.exec(src);
  return m && dessin(m[1]) ? m[1] : undefined;
}

export function Art({ nom, className = '' }: { nom: string; className?: string }) {
  const large = dessin(nom);
  const haut = dessin(`${nom}.haut`);
  if (!large) return null;
  return (
    <div className={`art${haut ? ' art--2' : ''} ${className}`.trim()}>
      <div className="art__large" dangerouslySetInnerHTML={{ __html: large }} />
      {haut && <div className="art__haut" dangerouslySetInnerHTML={{ __html: haut }} />}
    </div>
  );
}
