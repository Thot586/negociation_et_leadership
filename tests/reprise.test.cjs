// Installer Chromium avec `npx playwright install chromium`, ou indiquer son chemin dans CHROMIUM.
const assert = require('node:assert/strict');
const { after, before, test } = require('node:test');
const { chromium } = require('playwright');

const fiche = 'ecouter-et-verifier';

let serveur, navigateur, accueil;

before(async () => {
    const { createServer } = await import('vite');
    serveur = await createServer({ server: { host: '127.0.0.1', port: 0 } });
    await serveur.listen();
    accueil = serveur.resolvedUrls.local[0];
    navigateur = await chromium.launch({ executablePath: process.env.CHROMIUM || undefined });
});

after(async () => {
    await navigateur?.close();
    await serveur?.close();
});

async function pageMobile() {
    return navigateur.newPage({
        viewport: { width: 360, height: 740 },
        isMobile: true,
        hasTouch: true,
        reducedMotion: 'reduce',
    });
}

async function focusVisible(page) {
    return page.evaluate(() => {
        const cadre = document.activeElement.getBoundingClientRect();
        const couvre = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--barre-haut')) || 0;
        return cadre.height > 0 && cadre.top >= couvre - 1 && cadre.bottom <= innerHeight + 1;
    });
}

test('Reprendre rouvre les deux volets et replace le focus dans le second', async () => {
    const page = await pageMobile();
    try {
        await page.goto(`${accueil}#${fiche}`);
        await page.evaluate(() => document.fonts.ready);
        const volets = page.locator('.acc');
        const premier = volets.nth(0);
        const second = volets.nth(1);
        const id = await second.getAttribute('id');
        const premierId = await premier.getAttribute('id');
        await premier.locator('button.acc__btn').press('Enter');
        await second.locator('button.acc__btn').press('Enter');
        await second.locator('.acc__panel p').first().evaluate(p => {
            window.scrollTo(0, p.getBoundingClientRect().top + scrollY - 120);
        });
        const y = await page.evaluate(() => scrollY);
        // Une nouvelle page réinstalle le guide sans l'état React des volets.
        await page.goto(accueil);
        await page.getByRole('link', { name: /^Reprendre/ }).press('Enter');
        assert.equal(await premier.getAttribute('data-open'), 'true');
        assert.equal(await second.getAttribute('data-open'), 'true');
        assert.equal(await page.evaluate(() => document.activeElement.closest('.acc')?.id), id);
        assert.ok(await focusVisible(page));
        assert.ok(Math.abs((await page.evaluate(() => scrollY)) - y) <= 1);
        const position = await page.evaluate(() => JSON.parse(localStorage.getItem('position')));
        assert.deepEqual(position.sections, [premierId, id]);
        assert.equal(position.section, id);
    } finally {
        await page.close();
    }
});

test('Les positions enregistrées avec un seul volet se reprennent encore', async () => {
    const page = await pageMobile();
    try {
        const id = `${fiche}--exemples`;
        await page.addInitScript(pos => localStorage.setItem('position', JSON.stringify(pos)), {
            view: fiche,
            y: 0,
            section: id,
        });
        await page.goto(accueil);
        await page.getByRole('link', { name: /^Reprendre/ }).press('Enter');
        assert.equal(await page.locator('#' + id).getAttribute('data-open'), 'true');
        assert.ok(await focusVisible(page));
    } finally {
        await page.close();
    }
});
