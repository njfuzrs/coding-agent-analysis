#!/usr/bin/env node
// Static import closure of a built esbuild output, used by 05 §4.1.
// Usage: node dist-entry-closure.mjs <dist-dir> <entry-or-chunk-prefix> [...]
// An entry may be a file (cli.js) or a chunk prefix (main, launcher, lifecycle).

import fs from 'node:fs';
import path from 'node:path';

const [distDir, ...entries] = process.argv.slice(2);
if (!distDir || entries.length === 0) {
  console.error('usage: node dist-entry-closure.mjs <dist-dir> <entry|chunk-prefix> [...]');
  process.exit(2);
}

function resolveEntry(value) {
  const direct = path.join(distDir, value);
  if (fs.existsSync(direct)) return direct;
  const chunks = path.join(distDir, 'chunks');
  const match = fs.readdirSync(chunks).find((name) => name.startsWith(`${value}-`));
  if (!match) throw new Error(`entry not found: ${value}`);
  return path.join(chunks, match);
}

function localImports(file) {
  const text = fs.readFileSync(file, 'utf8');
  return [...text.matchAll(/from\s*["'](\.[^"']+)["']/gu)]
    .map((match) => path.normalize(path.join(path.dirname(file), match[1])));
}

for (const entry of entries) {
  const seen = new Set();
  const queue = [resolveEntry(entry)];
  let bytes = 0;
  while (queue.length > 0) {
    const file = queue.pop();
    if (seen.has(file)) continue;
    seen.add(file);
    bytes += fs.statSync(file).size;
    for (const dependency of localImports(file)) {
      if (fs.existsSync(dependency)) queue.push(dependency);
    }
  }
  const chunks = [...seen].filter((file) => file.includes(`${path.sep}chunks${path.sep}`));
  console.log(`${entry}\t${bytes} bytes\t${seen.size} files\t${chunks.length} chunks`);
}
