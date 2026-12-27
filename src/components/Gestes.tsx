/** L'accueil, puis le retour vers la page parente, en tête de chaque barre (naviguer.css et naviguer.js du socle). */
export function Gestes({ accueil = false, retour }: { accueil?: boolean; retour: string | null }) {
  return (
    <>
      <a className="lx-touche lx-touche--petite barre-accueil" href="#accueil" title="Accueil" aria-current={accueil ? 'page' : undefined}>
        <span>Accueil</span>
      </a>
      {retour && (
        <a className="lx-touche lx-touche--petite barre-retour" href={retour} title="Retour">
          <span>Retour</span>
        </a>
      )}
    </>
  );
}
