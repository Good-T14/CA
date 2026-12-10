// Produces ./dist containing only deployable static files (data/ is excluded unless --with-data).
import { cpSync, rmSync, mkdirSync, existsSync } from 'node:fs';
const withData = process.argv.includes('--with-data');
rmSync('dist', { recursive: true, force: true });
mkdirSync('dist', { recursive: true });
for (const p of ['index.html', 'src', 'vendor']) cpSync(p, `dist/${p}`, { recursive: true });
if (withData && existsSync('data')) cpSync('data', 'dist/data', { recursive: true });
console.log(`dist/ ready${withData ? ' (including data/)' : ''}`);
