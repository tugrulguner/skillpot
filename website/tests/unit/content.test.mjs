import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import test from 'node:test';

const root = join(dirname(fileURLToPath(import.meta.url)), '../..');
const read = (path) => readFile(join(root, path), 'utf8');
const publishedInstall = 'npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/v0.6.0 --skill claim-check';

test('published discovery selects v0.6.0 and describes nineteen available bundles', async () => {
  const [home, catalogue, map] = await Promise.all([
    read('src/content/docs/index.mdx'), read('src/content/docs/catalogue.md'), read('public/llms.txt'),
  ]);
  for (const text of [home, catalogue, map]) {
    assert.match(text, /v0\.6\.0/);
    assert.match(text, /invariant-audit/);
    assert.match(text, /performance-investigation/);
  }
  assert.ok(home.includes(publishedInstall));
  assert.match(home, /nineteen published skills/);
  assert.match(catalogue, /Invariant-audit — published in v0\.6\.0/);
  assert.match(catalogue, /Performance-investigation — published in v0\.6\.0/);
  assert.match(map, /releases\/tag\/v0\.6\.0/);
  assert.match(map, /Release-verification source-only first use.*release-verification-first-use\.md.*Not in v0\.6\.0/);
  assert.match(catalogue, /Release verification — source only/);
  assert.match(catalogue, /Audit evidence — source only/);
  assert.match(map, /Audit-evidence source-only first use.*audit-evidence-first-use\.md.*Not in v0\.6\.0/);
  assert.match(home, /Source only:.*Audit evidence.*audit-evidence-first-use\.md.*not in v0\.6\.0/);
  assert.match(home, /Source only:.*Release verification.*release-verification-first-use\.md.*not in v0\.6\.0/);
});

test('first-use workflows retain scope and permission boundaries', async () => {
  const home = await read('src/content/docs/index.mdx');
  const catalogue = await read('src/content/docs/catalogue.md');
  const map = await read('public/llms.txt');
  for (const text of [home, catalogue, map]) {
    assert.match(text, /verification-loop/);
    assert.match(text, /verification-loop-first-use\.md/);
    assert.match(text, /permission/);
    assert.match(text, /benchmark-audit/);
    assert.match(text, /benchmark-audit-first-use\.md/);
    assert.match(text, /benchmark-audit\.md/);
    assert.match(text, /does not run benchmarks|without benchmark or model execution/i);
    assert.match(text, /verification\.md/);
    assert.match(text, /document-actions/);
    assert.match(text, /inspection-only/i);
  }
  assert.match(home, /experiment-design/);
  assert.match(home, /not formal proof/);
  assert.match(home, /does not authorize optimization/);
});

test('catalogue and host setup documents are generated with site-local route links', async () => {
  const files = ['quickstart.md', 'catalogue.md', 'host-setup.md', 'authoring.md', 'provenance-refresh.md', 'limits.md'];
  for (const file of files) {
    const source = await read(`src/content/docs/${file}`);
    assert.doesNotMatch(source, /\]\((?:\/|\.\.?\/)(?:quickstart|catalogue|host-setup|authoring|provenance-refresh|limits|downloads)\//, `${file} route links should be canonical URLs`);
  }
});

test('public claim-check quick install exactly matches the stable tag', async () => {
  const [home, catalogue, map] = await Promise.all([
    read('src/content/docs/index.mdx'), read('src/content/docs/catalogue.md'), read('public/llms.txt'),
  ]);
  assert.ok(home.includes(publishedInstall));
  assert.match(catalogue, /claim-check/);
  assert.match(map, /tree\/v0\.6\.0 --skill claim-check/);
  assert.match(map, /nineteen skills/);
});

test('release history and current source excerpts are distinguished', async () => {
  const home = await read('src/content/docs/index.mdx');
  const excerpt = await read('src/components/SkillExcerpt.astro');
  assert.match(home, /Published v0\.6\.0 includes/);
  assert.match(home, /Published v0\.6\.0 includes \*\*decision-brief/);
  assert.match(excerpt, /published collection v0\.6\.0/);
  assert.match(excerpt, /generated from current source/);
});
