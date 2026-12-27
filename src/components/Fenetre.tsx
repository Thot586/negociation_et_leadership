import { useId, useLayoutEffect, useRef, type ReactNode } from 'react';

/**
 * Fenêtre fondée sur <dialog> et showModal() : Échap, le geste « retour » du téléphone et le retour du curseur à la
 * touche qui a ouvert viennent du navigateur. Sa tête (naviguer.css du socle) reste en haut : titre, « i », « Fermer ».
 * Un appui à côté ou sur un lien la ferme aussi.
 */
export function Fenetre({
  id,
  titre,
  dit,
  ouverte,
  fermer,
  className = '',
  children,
}: {
  id: string;
  titre: string;
  /** Ce que dit « i » : à quoi sert la fenêtre. Sans objet pour une fenêtre qui est elle-même une aide. */
  dit?: ReactNode;
  ouverte: boolean;
  fermer: () => void;
  className?: string;
  children: ReactNode;
}) {
  const ref = useRef<HTMLDialogElement>(null);
  const titreId = useId();
  const ditId = useId();

  // Avant les effets du contenu : il peut alors placer le curseur dans la fenêtre ouverte.
  useLayoutEffect(() => {
    const d = ref.current;
    if (!d) return;
    if (ouverte && !d.open) {
      d.showModal();
      // Le curseur va sur la page en cours ou sur le choix en cours.
      d.querySelector<HTMLElement>('[aria-current="page"], [aria-checked="true"]')?.focus();
    }
    if (!ouverte && d.open) d.close();
  }, [ouverte]);

  return (
    <dialog
      ref={ref}
      id={id}
      className={`fenetre lx-carte ${className}`}
      aria-labelledby={titreId}
      onClose={fermer}
      onClick={(e) => {
        const t = e.target as Element;
        if (t === ref.current || t.closest('a')) ref.current?.close();
      }}
    >
      <div className="fenetre__in">
        <div className="fenetre-tete">
          <h2 id={titreId}>{titre}</h2>
          {dit && (
            <button type="button" className="lx-touche lx-touche--petite fenetre-info" aria-expanded={false} aria-controls={ditId}>
              <span>Qu’est-ce que c’est ?</span>
            </button>
          )}
          <button type="button" className="lx-touche lx-touche--petite fenetre-fermer" onClick={() => ref.current?.close()}>
            Fermer
          </button>
        </div>
        {dit && (
          <p id={ditId} className="fenetre-dit" hidden>
            {dit}
          </p>
        )}
        {children}
      </div>
    </dialog>
  );
}
