// serve_cockpit.mjs: Local static server for Flywheel Unified 34-Package BuildLang WASM Cockpit.
import { createServer } from 'node:http';
import { readFileSync, existsSync } from 'node:fs';
import { join, extname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const DIR = fileURLToPath(new URL('.', import.meta.url));
const TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.wasm': 'application/wasm',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
};
const CSP = "default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'wasm-unsafe-eval'; connect-src 'self'; object-src 'none'; base-uri 'none'";

const port = Number(process.argv[2]) || 8744;
createServer((req, res) => {
  const path = decodeURIComponent(new URL(req.url, `http://127.0.0.1:${port}`).pathname);
  const rel = path === '/' ? 'cockpit.html' : path.replace(/^\/+/, '');
  const file = resolve(DIR, rel);
  if (!file.startsWith(DIR) || !existsSync(file) || !TYPES[extname(file)]) {
    res.writeHead(404).end();
    return;
  }
  res.writeHead(200, { 'content-type': TYPES[extname(file)], 'content-security-policy': CSP, 'cache-control': 'no-store' }).end(readFileSync(file));
}).listen(port, '127.0.0.1', () => console.log(`flywheel cockpit: http://127.0.0.1:${port}/`));
