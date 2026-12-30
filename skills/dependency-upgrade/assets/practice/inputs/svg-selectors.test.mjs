import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import test from 'node:test';

// Exercise the selector stack used by Astro, including the SVGO 4.1.0 overrides.
// Retire those overrides when SVGO accepts patched selector versions directly.
const fromAstro = createRequire(import.meta.resolve('astro'));
const { optimize } = fromAstro('svgo');

test('SVG style inlining preserves attribute and sibling selector scope', () => {
  const source = `<svg xmlns="http://www.w3.org/2000/svg">
    <style>g > path[data-tone="hot"] {fill:red} g > path:nth-child(2) {fill:blue}</style>
    <g><path data-tone="hot" d="M0 0h10v10Z"/><path d="M20 0h10v10Z"/></g>
    <path data-tone="hot" d="M40 0h10v10Z"/>
  </svg>`;
  const { data } = optimize(source, { plugins: ['inlineStyles'] });
  const paths = data.match(/<path\b[^>]*>/g);
  assert.equal(paths.length, 3);
  assert.match(paths[0], /style="fill:red"/);
  assert.match(paths[1], /style="fill:blue"/);
  assert.doesNotMatch(paths[2], /style=|fill=/);
  assert.doesNotMatch(data, /<style/);
});
