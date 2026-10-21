/* Worksheet Wonder — build per-grade PDF file lists for the freemium packs.
   Run from your project folder:  node tools/build-grade-filelist.mjs
   Reads assets/js/database.js and writes tools/grade-filelists/<grade>.txt,
   one PDF path per line. Use each list to copy that grade's PDFs into its
   Google Drive delivery folder. */
import fs from 'node:fs';
import path from 'node:path';

const dbPath = path.join('assets', 'js', 'database.js');
if (!fs.existsSync(dbPath)) {
    console.error('ERROR: run this from your project folder (assets/js/database.js not found).');
    process.exit(1);
}
const src = fs.readFileSync(dbPath, 'utf8');

// Match each worksheet object: capture id, grade, file (plain string or IMG + '...')
const re = /\{\s*id:\s*'([^']+)'[\s\S]*?grade:\s*'([^']+)'[\s\S]*?file:\s*(?:'([^']+)'|IMG\s*\+\s*'([^']+)')/g;
const byGrade = {};
let m, count = 0, skipped = 0;
while ((m = re.exec(src)) !== null) {
    const id = m[1], grade = m[2];
    let file = m[3] || (m[4] ? 'assets/images/' + m[4] : null);
    if (!file) { skipped++; continue; }
    (byGrade[grade] = byGrade[grade] || []).push({ id, file });
    count++;
}

const outDir = path.join('tools', 'grade-filelists');
fs.mkdirSync(outDir, { recursive: true });
for (const [grade, list] of Object.entries(byGrade).sort()) {
    const lines = list.map(x => x.file);
    fs.writeFileSync(path.join(outDir, grade + '.txt'), lines.join('\n') + '\n');
    console.log(grade + ': ' + lines.length + ' PDFs -> tools/grade-filelists/' + grade + '.txt');
}
console.log('Total worksheets: ' + count + (skipped ? (' (skipped ' + skipped + ' without file)') : ''));
console.log('Next: copy each grade\'s PDFs into its Google Drive delivery folder.');
