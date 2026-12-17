import { test, expect } from '@playwright/test';
import { pathToFileURL } from 'url';
import path from 'path';

// demo файлыг file:// URL болгоно
const pageUrl = (name: string) =>
  pathToFileURL(path.resolve(__dirname, '..', name)).href;

const DEMO = process.env.DEMO ?? 'demo-v1.html';

// Хуучин ID локаторын туршилт
test(`id локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});

// AI-ийн санал болгосон CSS локатор
test('AI CSS locator — demo-v2.html', async ({ page }) => {
  await page.goto(pageUrl('demo-v2.html'));
  await page.locator('form.auth-form button.btn-primary').click();
});

// Семантик локатор
test('Semantic locator — demo-v2.html', async ({ page }) => {
  await page.goto(pageUrl('demo-v2.html'));
  await page.getByRole('button', { name: 'Нэвтрэх' }).click();
});
test('Semantic locator — demo-v1.html', async ({ page }) => {
  await page.goto(pageUrl('demo-v1.html'));
  await page.getByRole('button', { name: 'Нэвтрэх' }).click();
});
