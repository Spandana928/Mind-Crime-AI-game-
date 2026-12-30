/**
 * Safely write a validated HTTPS production API URL into src/environments/environment.prod.ts
 * before compiling a production web bundle or Android APK.
 *
 * Usage:
 *   node scripts/set-prod-api.mjs https://your-render-service.onrender.com/api/v1
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const raw = (process.argv[2] || '').trim().replace(/\/+$/, '');
if (!raw) {
  console.error('Usage: node scripts/set-prod-api.mjs https://<your-backend>.onrender.com/api/v1');
  process.exit(1);
}

let parsed;
try {
  parsed = new URL(raw);
} catch {
  console.error(`Invalid URL: ${raw}`);
  process.exit(1);
}

if (parsed.protocol !== 'https:') {
  console.error('Refusing non-HTTPS API URL for production Android APK.');
  process.exit(1);
}
if (parsed.hostname === 'localhost' || parsed.hostname === '127.0.0.1' || /^192\.168\.|^10\.|^172\.(1[6-9]|2\d|3[01])\./.test(parsed.hostname)) {
  console.error('Refusing localhost or private LAN IP for production Android APK.');
  process.exit(1);
}

const apiUrl = raw.endsWith('/api/v1') ? raw : `${raw}/api/v1`;
const __dirname = path.dirname(fileURLToPath(import.meta.url));
const target = path.resolve(__dirname, '../src/environments/environment.prod.ts');
const content = `export const environment = {\n  production: true,\n  apiUrl: '${apiUrl}',\n  appName: 'MindCrime AI',\n};\n`;
fs.writeFileSync(target, content, 'utf8');
console.log(`Updated ${target} with HTTPS apiUrl: ${apiUrl}`);
