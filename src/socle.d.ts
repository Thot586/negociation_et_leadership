// Les modules du socle sont en JavaScript, sans types : ce que le site emploie est déclaré ici.
declare module '*/vendor/socle/barre.js' {
  /** Suit la barre fixe, écrit --barre-haut, et rend la fonction qui arrête. */
  export function suisLaBarre(barre: HTMLElement): () => void;
}
