import fs from 'fs';
import path from 'path';
import crypto from 'crypto';
import { execSync } from 'child_process';
import { fileURLToPath } from 'url';
import { createRequire } from 'module';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);

const distDir = path.join(__dirname, 'dist');
const assetsDir = path.join(distDir, 'assets');

function buildWithEsbuildAndTailwind() {
  const esbuild = require('esbuild');

  fs.mkdirSync(assetsDir, { recursive: true });
  for (const f of fs.readdirSync(assetsDir)) {
    fs.unlinkSync(path.join(assetsDir, f));
  }

  const tmpJs = path.join(assetsDir, 'bundle.tmp.js');
  const tmpCss = path.join(assetsDir, 'style.tmp.css');

  // 1. Bundle React + JSX via esbuild (handles JSX, ESM, Recharts, Lucide, Axios, Router)
  esbuild.buildSync({
    entryPoints: [path.join(__dirname, 'src', 'main.jsx')],
    bundle: true,
    minify: true,
    format: 'esm',
    target: ['es2020'],
    jsx: 'automatic',
    outfile: tmpJs,
    define: {
      'process.env.NODE_ENV': '"production"',
      'import.meta.env.MODE': '"production"',
      'import.meta.env.PROD': 'true',
      'import.meta.env.DEV': 'false',
    },
    loader: {
      '.js': 'jsx',
      '.jsx': 'jsx',
      '.css': 'empty',
      '.svg': 'dataurl',
      '.png': 'dataurl',
      '.jpg': 'dataurl',
    },
  });

  // 2. Compile Tailwind CSS
  const twBin = process.platform === 'win32'
    ? path.join(__dirname, 'node_modules', '.bin', 'tailwindcss.cmd')
    : path.join(__dirname, 'node_modules', '.bin', 'tailwindcss');

  execSync(
    `"${twBin}" -c "${path.join(__dirname, 'tailwind.config.js')}" -i "${path.join(__dirname, 'src', 'index.css')}" -o "${tmpCss}" --minify`,
    { cwd: __dirname, stdio: 'inherit' }
  );

  // 3. Content-hash filenames for cache busting
  const jsBuf = fs.readFileSync(tmpJs);
  const cssBuf = fs.readFileSync(tmpCss);
  const jsHash = crypto.createHash('sha256').update(jsBuf).digest('hex').slice(0, 8);
  const cssHash = crypto.createHash('sha256').update(cssBuf).digest('hex').slice(0, 8);

  const jsName = `index-${jsHash}.js`;
  const cssName = `index-${cssHash}.css`;
  fs.renameSync(tmpJs, path.join(assetsDir, jsName));
  fs.renameSync(tmpCss, path.join(assetsDir, cssName));

  // 4. Generate dist/index.html from index.html
  let html = fs.readFileSync(path.join(__dirname, 'index.html'), 'utf-8');
  html = html.replace(
    /<script\s+type="module"\s+src="\/src\/main\.jsx"><\/script>/,
    `<script type="module" crossorigin src="/assets/${jsName}"></script>\n    <link rel="stylesheet" crossorigin href="/assets/${cssName}">`
  );
  fs.writeFileSync(path.join(distDir, 'index.html'), html, 'utf-8');

  console.log(`Built frontend assets: dist/assets/${jsName} (${(jsBuf.length / 1024).toFixed(1)} kB), dist/assets/${cssName} (${(cssBuf.length / 1024).toFixed(1)} kB)`);
}

// Try Vite build first; if native Rollup binary is blocked by Application Control, use esbuild + Tailwind
try {
  execSync('npx vite build', { cwd: __dirname, stdio: 'pipe' });
  console.log('Frontend built via Vite.');
} catch (err) {
  console.log('Vite native Rollup unavailable; building production bundle via esbuild + Tailwind CSS...');
  buildWithEsbuildAndTailwind();
}
