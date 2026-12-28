import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import test from 'node:test';

const root = join(dirname(fileURLToPath(import.meta.url)), '../..');
const read = (path) => readFile(join(root, path), 'utf8');
const publishedInstall = 'npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/v0.7.0 --skill claim-check';

test('published discovery selects v0.7.0 and describes twenty-one available bundles', async () => {
  const [home, catalogue, map] = await Promise.all([
    read('src/content/docs/index.mdx'), read('src/content/docs/catalogue.md'), read('public/llms.txt'),
  ]);
  for (const text of [home, catalogue, map]) {
    assert.match(text, /v0\.7\.0/);
    assert.match(text, /invariant-audit/);
    assert.match(text, /performance-investigation/);
  }
  for (const text of [home, catalogue, map]) assert.ok(text.includes(publishedInstall));
  assert.match(home, /twenty-one published skills/);
  assert.match(catalogue, /Invariant-audit — published in v0\.7\.0/);
  assert.match(catalogue, /Performance-investigation — published in v0\.7\.0/);
  assert.match(map, /releases\/tag\/v0\.7\.0/);
  assert.match(map, /Release-verification published first use.*release-verification-first-use\.md.*Included in v0\.7\.0/);
  assert.match(catalogue, /Release verification — included in v0.7.0/);
  assert.match(catalogue, /Audit evidence — included in v0.7.0/);
  assert.match(map, /Audit-evidence published first use.*audit-evidence-first-use\.md.*Included in v0\.7\.0/);
  assert.match(home, /New in v0\.7\.0:.*Audit evidence.*audit-evidence-first-use\.md/);
  assert.match(home, /New in v0\.7\.0:.*Release verification.*release-verification-first-use\.md/);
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
  for (const text of [home, catalogue, map]) assert.ok(text.includes(publishedInstall));
  assert.match(catalogue, /claim-check/);
  assert.match(map, /tree\/v0\.7\.0 --skill claim-check/);
  assert.match(map, /twenty-one skills/);
});

test('release history and current source excerpts are distinguished', async () => {
  const home = await read('src/content/docs/index.mdx');
  const excerpt = await read('src/components/SkillExcerpt.astro');
  assert.match(home, /Published v0\.7\.0 includes/);
  assert.match(home, /Published v0\.7\.0 includes \*\*decision-brief/);
  assert.match(excerpt, /published collection v0\.7\.0/);
  assert.match(excerpt, /generated from current source/);
});

test('architecture planning stays separate from the published install', async () => {
  for (const path of ['src/content/docs/index.mdx', 'src/content/docs/catalogue.md', 'public/llms.txt']) {
    const text = await read(path);
    assert.match(text, /source only[^\n]*architecture-planning-first-use\.md[^\n]*not in v0\.7\.0|Architecture planning — source only\n\n[^\n]*not in v0\.7\.0[^\n]*architecture-planning-first-use\.md/i);
    assert.ok(text.includes(publishedInstall));
    assert.doesNotMatch(text, /tree\/v0\.7\.0 --skill architecture-planning/);
  }
});

test('example regression check is discoverable without changing the stable selection', async () => {
  for (const path of ['src/content/docs/index.mdx', 'src/content/docs/catalogue.md', 'public/llms.txt']) {
    const text = await read(path);
    const section = text.split(/^## /m).find(part => part.includes('example-regression-check-first-use.md'));
    assert.ok(section, path);
    assert.match(section, /source only/i);
    assert.match(section, /not in v0\.7\.0/i);
    assert.match(section, /example-regression\.md/);
    assert.ok(text.includes(publishedInstall));
    assert.doesNotMatch(text, /tree\/v0\.7\.0 --skill example-regression-check/);
  }
});

test('change qualification is discoverable without changing the stable selection', async () => {
  for (const path of ['src/content/docs/index.mdx', 'src/content/docs/catalogue.md', 'public/llms.txt']) {
    const text = await read(path);
    const section = text.split(/\n\n|\n(?=- )/).find(part => part.includes('change-qualification-first-use.md'));
    assert.ok(section, path);
    assert.match(text, /change qualification[^\n]*source only|source only[^\n]*change qualification/i);
    assert.match(section, /not in v0\.7\.0/i);
    assert.match(section, /change-qualification\.md/);
    assert.ok(text.includes(publishedInstall));
    assert.doesNotMatch(text, /tree\/v0\.7\.0 --skill change-qualification/);
  }
});
