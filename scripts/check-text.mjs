// Contrôle des textes du site : règles de rédaction du projet (voir CLAUDE.md).
// Lance : npm run check:text
import { readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';

// Les fiches vivent dans src/content/fiches/ : le contenu se lit avec ses sous-dossiers.
const tree = (dir) =>
  readdirSync(dir, { withFileTypes: true }).flatMap((d) => (d.isDirectory() ? tree(join(dir, d.name)) : [join(dir, d.name)]));

const files = [
  ...tree('src/content'),
  ...readdirSync('src/components').map((f) => join('src/components', f)),
  ...readdirSync('src/presentation').map((f) => join('src/presentation', f)),
  'src/App.tsx',
].filter((f) => /\.(ts|tsx)$/.test(f) && !f.endsWith('types.ts'));

// Le tiret cadratin est refusé partout : code, commentaires, scripts, documents.
// Le dossier recherche/ garde ses notes de travail et n'est pas contrôlé.
const walk = (dir) =>
  readdirSync(dir, { withFileTypes: true }).flatMap((d) => {
    const p = join(dir, d.name);
    if (d.isDirectory()) return ['node_modules', 'dist', 'dist-single', '.git', 'recherche', 'qa'].includes(d.name) ? [] : walk(p);
    return /\.(ts|tsx|mjs|js|css|html|md|yml|py|json|svg)$/.test(d.name) && d.name !== 'package-lock.json' ? [p] : [];
  });
let dashes = 0;
for (const f of walk('.')) {
  const lines = readFileSync(f, 'utf8').split('\n');
  lines.forEach((l, i) => {
    if (l.includes('\u2014')) {
      console.log(`✗ ${f}:${i + 1} contient un tiret cadratin`);
      dashes++;
    }
  });
}
// Titres d'articles et affirmation du public : longueur libre.
const longOk = [/sources\.ts$/];
const sentenceOk = [];

// Formules jugées robotiques ou forcées, et mots exclus par le FALC.
const banned = [
  /\u2014/, // tiret cadratin : jamais
  /(?<!\p{L})nous(?!\p{L})/iu,
  /(?<!\p{L})on(?!\p{L})/iu,
  /\betc\./i,
  /;/,
  /la leçon est simple/i,
  /retenez/i,
  /le principe tient/i,
  /c'est tout l'intérêt|c’est tout l’intérêt/i,
  /le meilleur réflexe/i,
  /ce qui change tout/i,
  /rassurez-vous/i,
  /c[’']est tout à fait normal/i,
  /\bregardons\b|voyons ensemble|prenons le temps/i,
  /plus simple qu[’']il n[’']y paraît/i,
  /\bmieux vaut\b/i,
  /à vous de/i,
  /\bVers\b/,
  /\bDu .+ au .+/,
  /plutôt que/i,
  /un excellent point de départ/i,
  /cet espace permet/i,
  // Mode d'emploi de la page : les lecteurs le voient, inutile de l'écrire.
  /s[’']agrandit/i,
  /un clic/i,
  /cliquez/i,
  /selon vos besoins/i,
  /servent? d[’']exemples?/i,
  /ce schéma/i,
  /flèches? du clavier/i,
  /mots surlignés/i,
  /enregistré/i,
  /ce qu[’']il faut écrire/i,
  // Titre étiquette suivi d'un compte : « Votre attitude : 6 repères », « Après l'activité, 3 questions ».
  /\p{L}\s?[:,] \d+ \p{L}+$/u,
  /\d+ repères/i,
  // Antithèse « X, pas Y » et ordres à la 2e personne hors citation.
  /, pas (le|la|les|un|une|sur|sa|son|ses)\b/i,
  /(^|[.!?] )(Posez|Faites|Notez|Pensez|Évitez|Dites)\b/,
];

let problems = 0;
let long = 0;
for (const f of files) {
  const src = readFileSync(f, 'utf8');
  // Chaînes entre apostrophes droites (le texte du site utilise l'apostrophe typographique ’).
  const strings = [...src.matchAll(/'((?:[^'\\\n]|\\.){12,})'/g)].map((m) => m[1]);
  for (const s of strings) {
    if (!/[a-zà-ÿ]{3,} [a-zà-ÿ]{2,}/i.test(s) || /^[\w./-]+$/.test(s) || s.includes('var(--')) continue;
    const plain = s.replace(/\[\[[^|\]]+\|([^\]]+)\]\]/g, '$1').replace(/\[\[([^\]]+)\]\]/g, '$1').replace(/\*\*/g, '');
    const rules = longOk.some((r) => r.test(f)) ? [banned[0]] : banned;
    for (const re of rules) {
      if (re.test(plain) && !/https?:|doi/.test(plain)) {
        console.log(`✗ ${f} : « ${plain} » contient ${re}`);
        problems++;
      }
    }
    for (const sentence of plain.split(/(?<=[.?!»])\s+/)) {
      const words = sentence.split(/\s+/).filter((w) => /[\p{L}\d]/u.test(w));
      if (words.length > 12 && !longOk.some((r) => r.test(f)) && !sentenceOk.includes(sentence)) {
        console.log(`· phrase de ${words.length} mots (${f}) : ${sentence}`);
        long++;
      }
    }
  }
}
console.log(`\n${problems} problème(s), ${dashes} tiret(s) cadratin(s), ${long} phrase(s) de plus de 12 mots.`);
process.exit(problems || dashes ? 1 : 0);
