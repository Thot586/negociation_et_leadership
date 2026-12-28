import { useEffect, useRef, useState } from 'react';
import type { Video } from '../content/types';
import { fr } from '../lib/text';
import { Icon } from './Icon';

/**
 * Lecteur de vidéo pas à pas.
 * La vidéo se lit d'une traite. La barre d'étapes suit la lecture et permet d'aller à une étape.
 * Sous la vidéo : le titre de l'étape en cours, « Revoir la vidéo » à la fin,
 * le texte complet et la vidéo à télécharger.
 */
const PORTRAIT = '(max-width: 640px) and (orientation: portrait)';
type Reprise = { temps: number; lecture: boolean; fin: boolean };

export function VideoPlayer({ video }: { video: Video }) {
  const ref = useRef<HTMLVideoElement>(null);
  const reprise = useRef<Reprise | null>(null);
  const [step, setStep] = useState(0);
  const [ended, setEnded] = useState(false);
  const [narrow, setNarrow] = useState(() => !!video.portrait && window.matchMedia(PORTRAIT).matches);
  const file = narrow && video.portrait ? video.portrait : video;

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const mq = window.matchMedia(PORTRAIT);
    let source: string | undefined;

    const changerDeFormat = () => {
      const format = mq.matches && video.portrait ? video.portrait : video;
      if (source === format.src) return;
      // Une deuxième rotation peut arriver avant le chargement du premier format.
      if (source !== undefined) {
        reprise.current ??= { temps: el.currentTime, lecture: !el.paused && !el.ended, fin: el.ended };
      }
      source = format.src;
      setNarrow(format !== video);
      el.poster = format.poster;
      if (el.getAttribute('src') !== source) el.src = source;
    };

    const sync = () => {
      if (reprise.current) return;
      let k = 0;
      video.steps.forEach((s, i) => {
        if (el.currentTime + 0.05 >= s.t) k = i;
      });
      setStep(k);
    };
    const restaurer = () => {
      const place = reprise.current;
      if (!place || el.currentSrc !== el.src) return;
      reprise.current = null;
      const temps = place.fin ? el.duration : Math.min(place.temps, el.duration);
      if (Number.isFinite(temps)) el.currentTime = temps;
      setEnded(place.fin);
      sync();
      if (place.lecture) void el.play().catch(() => undefined);
    };
    const onEnd = () => setEnded(true);
    const onPlay = () => setEnded(false);
    el.addEventListener('loadedmetadata', restaurer);
    el.addEventListener('timeupdate', sync);
    el.addEventListener('seeked', sync);
    el.addEventListener('ended', onEnd);
    el.addEventListener('play', onPlay);
    changerDeFormat();
    if (video.portrait) mq.addEventListener('change', changerDeFormat);
    return () => {
      reprise.current = null;
      mq.removeEventListener('change', changerDeFormat);
      el.removeEventListener('loadedmetadata', restaurer);
      el.removeEventListener('timeupdate', sync);
      el.removeEventListener('seeked', sync);
      el.removeEventListener('ended', onEnd);
      el.removeEventListener('play', onPlay);
    };
  }, [video]);

  const goTo = (t: number) => {
    const el = ref.current;
    if (!el) return;
    if (reprise.current) {
      reprise.current = { temps: t, lecture: true, fin: false };
      return;
    }
    el.currentTime = t;
    void el.play().catch(() => undefined);
  };

  const current = video.steps[step];

  return (
    <figure className={`vid${narrow ? ' vid--portrait' : ''}`}>
      <div className="vid__screen lx-niche">
        <video ref={ref} controls playsInline preload="metadata" aria-label={video.title} />
      </div>
      <ol className="vid__steps" aria-label="Étapes de la vidéo">
        {video.steps.map((s, i) => (
          <li key={s.t}>
            <button
              type="button"
              className={`lx-touche lx-touche--petite vid__step${i === step ? ' is-on' : ''}${i < step ? ' is-done' : ''}`}
              aria-current={i === step ? 'step' : undefined}
              onClick={() => goTo(s.t)}
            >
              {fr(s.label)}
            </button>
          </li>
        ))}
      </ol>
      <figcaption className="vid__now">
        <span className="vid__now-label">{fr(current.label)}</span>
        <span>{fr(current.title)}</span>
      </figcaption>
      <div className="vid__actions">
        {ended && (
          <button type="button" className="lx-touche lx-touche--pleine" onClick={() => goTo(0)}>
            <Icon name="replay" />
            Revoir la vidéo
          </button>
        )}
        <a className="vid__dl" href={file.src} download>
          <Icon name="download" />
          Télécharger la vidéo
        </a>
      </div>
      <details className="vid__text">
        <summary>Texte de la vidéo</summary>
        {video.steps.map((s) => (
          <section key={s.t}>
            <h4>{fr(s.title)}</h4>
            {s.lines.map((l, i) => (
              <p key={i}>{fr(l)}</p>
            ))}
          </section>
        ))}
      </details>
    </figure>
  );
}
