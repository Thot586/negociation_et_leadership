import { Fragment, type ReactNode } from 'react';
import { Term } from '../components/Term';

/**
 * Typographie française : espaces insécables avant ? ! : et dans « »,
 */
export function fr(s: string): string {
  return s
    .replace(/« /g, '« ')
    .replace(/ »/g, ' »')
    .replace(/ ([?!])/g, ' $1')
    .replace(/ :/g, ' :')
    .replace(/(\d) (?=[\p{L}+])/gu, '$1 ')
    .replace(/(Mme|M\.) /g, '$1 ');
}

const TOKEN = /\*\*(.+?)\*\*|\[\[([a-z0-9-]+)(?:\|([^\]]+))?\]\]/g;

/** Texte enrichi : **gras** et [[id|mot du glossaire]]. */
export function rich(s: string): ReactNode {
  const out: ReactNode[] = [];
  let last = 0;
  let k = 0;
  for (const m of s.matchAll(TOKEN)) {
    const i = m.index ?? 0;
    if (i > last) out.push(fr(s.slice(last, i)));
    if (m[1] !== undefined) {
      out.push(<strong key={k++}>{rich(m[1])}</strong>);
    } else {
      out.push(<Term key={k++} id={m[2]} label={m[3] ? fr(m[3]) : undefined} />);
    }
    last = i + m[0].length;
  }
  if (last < s.length) out.push(fr(s.slice(last)));
  return out.length === 1 ? out[0] : <>{out.map((n, j) => <Fragment key={j}>{n}</Fragment>)}</>;
}

/** Une phrase par ligne. */
export function Lines({ lines, className, as = 'p' }: { lines: string[]; className?: string; as?: 'p' | 'div' }) {
  const Tag = as;
  return (
    <Tag className={`lines${className ? ` ${className}` : ''}`}>
      {lines.map((l, i) => (
        <span className="line" key={i}>
          {rich(l)}
        </span>
      ))}
    </Tag>
  );
}
