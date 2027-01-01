import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import test from 'node:test';

const root = join(dirname(fileURLToPath(import.meta.url)), '../..');
const read = (path) => readFile(join(root, path), 'utf8');
const publishedInstall = 'npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/v0.9.0 --skill claim-check';

test('published discovery selects v0.9.0 and describes twenty-seven available bundles', async () => {
  const [home, catalogue, map] = await Promise.all([
    read('src/content/docs/index.mdx'), read('src/content/docs/catalogue.md'), read('public/llms.txt'),
  ]);
  for (const text of [home, catalogue, map]) {
    assert.match(text, /v0\.9\.0/);
    assert.match(text, /invariant-audit/);
    assert.match(text, /performance-investigation/);
  }
  for (const text of [home, catalogue, map]) assert.ok(text.includes(publishedInstall));
  assert.match(home, /twenty-seven published skills/);
  assert.match(catalogue, /Invariant-audit — published in v0\.9\.0/);
  assert.match(catalogue, /Performance-investigation — published in v0\.9\.0/);
  assert.match(map, /releases\/tag\/v0\.9\.0/);
  assert.match(map, /Release-verification published first use.*release-verification-first-use\.md.*Included in v0\.9\.0/);
  assert.match(catalogue, /Release verification — included in v0.9.0/);
  assert.match(catalogue, /Audit evidence — included in v0.9.0/);
  assert.match(map, /Audit-evidence published first use.*audit-evidence-first-use\.md.*Included in v0\.9\.0/);
  assert.match(home, /Included in v0\.9\.0:.*Audit evidence.*audit-evidence-first-use\.md/);
  assert.match(home, /Included in v0\.9\.0:.*Release verification.*release-verification-first-use\.md/);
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
  assert.match(map, /tree\/v0\.9\.0 --skill claim-check/);
  assert.match(map, /twenty-seven skills/);
});

test('release history and current source excerpts are distinguished', async () => {
  const home = await read('src/content/docs/index.mdx');
  const excerpt = await read('src/components/SkillExcerpt.astro');
  assert.match(home, /Published v0\.9\.0 includes/);
  assert.match(home, /Published v0\.9\.0 includes \*\*decision-brief/);
  assert.match(excerpt, /published collection v0\.9\.0/);
  assert.match(excerpt, /generated from current source/);
});

for (const name of ['architecture-planning', 'example-regression-check', 'change-qualification']) {
  test(`${name} is published and discoverable`, async () => {
    for (const path of ['src/content/docs/index.mdx', 'src/content/docs/catalogue.md', 'public/llms.txt']) {
      const text = await read(path);
      const section = text.split(path.includes('catalogue') ? /^## /m : /\n/).find(part => part.includes(`${name}-first-use.md`));
      assert.ok(section, path);
      const report = { 'architecture-planning': 'architecture-plan.md',
        'example-regression-check': 'example-regression.md', 'change-qualification': 'change-qualification.md' }[name];
      assert.ok(section.includes(report), path);
      assert.match(section, /(?:new in|included in) v0\.9\.0/i);
      assert.doesNotMatch(section, /source only|not in v0\.9\.0/i);
      assert.ok(text.includes(publishedInstall));
      assert.ok(!text.includes('tree/v0.8.0'));
      assert.ok(text.includes('releases/v0.9.0.md'));
    }
  });
}

test('flaky test guide is included in v0.9.0 and preserves the stable example', async () => {
  for (const path of ['src/content/docs/index.mdx', 'src/content/docs/catalogue.md', 'src/content/docs/quickstart.md', 'public/llms.txt']) {
    const text = await read(path);
    const rows = text.split('\n').filter(line => line.includes('flaky-test-investigation-first-use.md'));
    assert.equal(rows.length, 1, path);
    assert.match(rows[0], /new in v0\.9\.0/i);
    assert.doesNotMatch(rows[0], /source only|not in v0\.9\.0/i);
    assert.ok(rows[0].includes('flaky-test.md'));
    const stable = path.endsWith('/quickstart.md') ? publishedInstall.replace('claim-check', 'decision-brief') : publishedInstall;
    assert.ok(text.includes(stable), path);
    assert.ok(!text.includes('tree/v0.8.0 --skill flaky-test-investigation'));
  }
});

test('dependency upgrade guide is included in v0.9.0 and preserves the stable example', async () => {
  for (const path of ['src/content/docs/index.mdx', 'src/content/docs/catalogue.md', 'src/content/docs/quickstart.md', 'src/content/docs/host-setup.md', 'public/llms.txt']) {
    const text = await read(path);
    const rows = text.split('\n').filter(line => line.includes('dependency-upgrade-first-use.md'));
    assert.equal(rows.length, 1, path);
    assert.match(rows[0], /new in v0\.9\.0/i);
    assert.doesNotMatch(rows[0], /source only|not in v0\.9\.0/i);
    assert.ok(rows[0].includes('dependency-upgrade.md'));
    const stable = /\/(quickstart|host-setup)\.md$/.test(path) ? publishedInstall.replace('claim-check', 'decision-brief') : publishedInstall;
    assert.ok(text.includes(stable), path);
    assert.ok(!text.includes('tree/v0.8.0 --skill dependency-upgrade'));
  }
});

test('migration planning guide is included in v0.9.0 and preserves the stable example', async () => {
  for (const path of ['src/content/docs/index.mdx', 'src/content/docs/catalogue.md', 'src/content/docs/quickstart.md', 'src/content/docs/host-setup.md', 'public/llms.txt']) {
    const text = await read(path);
    const rows = text.split('\n').filter(line => line.includes('migration-planning-first-use.md'));
    assert.equal(rows.length, 1, path);
    assert.match(rows[0], /new in v0\.9\.0/i);
    assert.doesNotMatch(rows[0], /source only|not in v0\.9\.0/i);
    assert.ok(rows[0].includes('migration-plan.md'));
    const stable = /\/(quickstart|host-setup)\.md$/.test(path) ? publishedInstall.replace('claim-check', 'decision-brief') : publishedInstall;
    assert.ok(text.includes(stable), path);
    assert.ok(!text.includes('tree/v0.8.0 --skill migration-planning'));
  }
});
