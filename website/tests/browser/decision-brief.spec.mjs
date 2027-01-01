import { test, expect } from '@playwright/test';

test('released decision workflow uses current defaults and preserves its release history', async ({ page, request }, info) => {
  await page.goto('/');
  await expect(page.locator('.overview')).toContainText('decision-brief');
  await expect(page.locator('.overview')).toContainText('Published v0.9.0 includes');
  await expect(page.locator('.install code')).toHaveText('npx skills@1.7.6 add https://github.com/tugrulguner/skillpot/tree/v0.9.0 --skill claim-check');
  await expect(page.locator('.overview')).toContainText('Published v0.9.0 contains twenty-seven skills');
  await expect(page.locator('.overview').getByRole('link', { name: 'v0.9.0', exact: true })).toHaveAttribute('href', 'https://github.com/tugrulguner/skillpot/releases/tag/v0.9.0');
  await page.goto('/catalogue/');
  const body = page.locator('.sl-markdown-content');
  await expect(body).toContainText('Published v0.9.0 contains twenty-seven skills');
  await expect(body).not.toContainText('reviewed, unreleased');
  await expect(body).toContainText('version 0.1.1 in v0.9.0');
  await expect(body.getByRole('link', { name: 'decision-brief', exact: true })).toHaveAttribute('href', 'https://github.com/tugrulguner/skillpot/blob/main/skills/decision-brief/SKILL.md');
  for (const width of [1280, 390]) {
    await page.setViewportSize({ width, height: 900 });
    await body.getByRole('link', { name: 'decision-brief', exact: true }).scrollIntoViewIfNeeded();
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
    await page.screenshot({ path: info.outputPath(`decision-catalogue-${width}.png`) });
  }
  const markdown = await request.get('/downloads/catalogue.md');
  expect(markdown.ok()).toBe(true);
  expect(await markdown.text()).toContain('Published v0.9.0 contains twenty-seven skills');
  expect(await markdown.text()).toContain('Invariant-audit — published in v0.9.0');
  expect(await markdown.text()).toContain('Performance-investigation — published in v0.9.0');
  const map = await request.get('/llms.txt');
  expect(map.ok()).toBe(true);
  const text = await map.text();
  expect(text).toContain('Published collection v0.9.0');
  expect(text).toContain('invariant-audit');
  expect(text).toContain('releases/tag/v0.9.0');
  expect(text).not.toContain('v0.2.0');
});

test('catalogue opens the release-pinned first-use steps', async ({ page }, info) => {
  for (const width of [1280, 390]) {
    await page.setViewportSize({ width, height: 900 });
    await page.goto('/catalogue/');
    const guide = page.locator('.sl-markdown-content').getByRole('link', { name: 'decision-brief first-use guide', exact: true });
    await expect(guide).toHaveAttribute('href', '/host-setup/#try-decision-brief-from-reviewed-source');
    await guide.click();
    await expect(page).toHaveURL(/\/host-setup\/#try-decision-brief-from-reviewed-source$/);
    await expect(page.getByRole('heading', { name: 'Try decision-brief from reviewed source', exact: true })).toBeVisible();
    const content = page.locator('.sl-markdown-content');
    await expect(content).toContainText('a2bc648f47549344922279e508210ad3b3119e67');
    await expect(content).toContainText('decision-brief-output/evidence.md');
    await expect(content).toContainText('included in published v0.9.0');
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
    await page.screenshot({ path: info.outputPath(`decision-first-use-${width}.png`) });
  }
});
