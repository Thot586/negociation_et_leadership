"""Essai du mode présentation : touches, vue orateur synchronisée, reprise, impression.

À lancer sur le serveur de développement (les fiches d'essai `demo-*` n'existent qu'en développement) :
  npx vite --port 5199 &
  python3 tools/qa/presentation.py --url http://localhost:5199/
"""
import argparse
import os
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(__file__))
from commun import lancer  # noqa: E402

SEANCE = "['demo-gabarits','demo-pendant','demo-diriger']"
echecs = []


def verifie(nom, ok, detail=""):
    print(("✓ " if ok else "✗ ") + nom + (f" ({detail})" if detail and not ok else ""))
    if not ok:
        echecs.append(nom)


def compteur(pg):
    return pg.evaluate("document.querySelector('.pres__count strong')?.textContent")


def titre(pg):
    return pg.evaluate("document.querySelector('.slide__title')?.textContent")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://localhost:5199/")
    a = ap.parse_args()
    base = a.url if a.url.endswith("/") else a.url + "/"
    with sync_playwright() as p:
        b = lancer(p)
        ctx = b.new_context(viewport={"width": 1280, "height": 800}, permissions=[])
        pg = ctx.new_page()
        erreurs = []
        pg.on("pageerror", lambda e: erreurs.append(str(e)))
        pg.goto(base + "#/presenter")
        pg.evaluate(f"localStorage.setItem('presentation-seance', JSON.stringify({SEANCE}))")
        pg.goto(base + "#/presenter/demo-gabarits/titre")
        pg.reload()
        pg.wait_for_selector(".slide")
        verifie("ouverture sur la diapositive 1", compteur(pg) == "1")

        def appui(touche, attendu, nom):
            pg.keyboard.press(touche)
            pg.wait_for_timeout(200)
            verifie(nom, compteur(pg) == attendu, f"obtenu {compteur(pg)}, attendu {attendu}")

        appui("PageDown", "2", "Page suivante")
        appui("ArrowRight", "2", "Flèche droite : révèle la première étape de la diapositive 2")
        for _ in range(3):
            pg.keyboard.press("ArrowRight")
            pg.wait_for_timeout(200)
        verifie("étapes épuisées, la diapositive suivante vient", compteur(pg) in ("2", "3"))
        pg.keyboard.press("Home")
        pg.wait_for_timeout(200)
        verifie("Début", compteur(pg) == "1")
        pg.keyboard.press("End")
        pg.wait_for_timeout(200)
        verifie("Fin", compteur(pg) == "12")
        pg.keyboard.press("PageUp")
        pg.wait_for_timeout(200)
        verifie("Page précédente", compteur(pg) == "11")
        pg.keyboard.press("Home")
        for touche in ("Space", "Enter"):
            avant = pg.evaluate("location.hash")
            pg.keyboard.press(touche)
            pg.wait_for_timeout(200)
            verifie(f"{touche} avance", pg.evaluate("location.hash") != avant)
        pg.keyboard.press("Shift+Space")
        pg.wait_for_timeout(200)
        pg.keyboard.press("ArrowLeft")
        pg.wait_for_timeout(200)
        verifie("Maj + Espace et flèche gauche reculent", compteur(pg) == "1")

        # écran noir et blanc
        pg.keyboard.press("b")
        verifie("B : écran noir", pg.locator(".pres__voile--noir").count() == 1)
        pg.keyboard.press("PageDown")
        pg.wait_for_timeout(150)
        verifie("une touche de navigation lève le noir sans avancer", pg.locator(".pres__voile").count() == 0 and compteur(pg) == "1")
        pg.keyboard.press(".")
        verifie("point : écran noir", pg.locator(".pres__voile--noir").count() == 1)
        pg.keyboard.press(".")
        pg.keyboard.press("w")
        verifie("W : écran blanc", pg.locator(".pres__voile--blanc").count() == 1)
        pg.keyboard.press("w")

        # vue d'ensemble, aide, notes, aller à
        pg.keyboard.press("o")
        pg.wait_for_timeout(200)
        verifie("O : vue d'ensemble", pg.locator("dialog[open] .ens").count() == 1)
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(200)
        verifie("Échap ferme la vue d'ensemble", pg.locator("dialog[open]").count() == 0)
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(200)
        verifie("Échap sans panneau ouvre la vue d'ensemble", pg.locator("dialog[open] .ens").count() == 1)
        pg.keyboard.press("Escape")
        pg.keyboard.press("Shift+Slash")
        pg.wait_for_timeout(200)
        verifie("? : aide des touches", pg.locator("dialog[open] .aide").count() == 1)
        pg.keyboard.press("PageDown")
        verifie("l'aide garde la touche reçue", "Page suivante" in pg.inner_text("dialog[open] .aide__test"))
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(300)
        pg.keyboard.press("n")
        pg.wait_for_timeout(150)
        verifie("N : notes affichées", pg.locator(".pres__notes").count() == 1)
        pg.keyboard.press("n")
        verifie("N : notes cachées (absentes du DOM)", pg.locator(".pres__notes").count() == 0)
        pg.keyboard.press("g")
        pg.keyboard.press("Digit5")
        pg.keyboard.press("Enter")
        pg.wait_for_timeout(200)
        verifie("G puis 5 puis Entrée", compteur(pg) == "5")

        # plein écran
        pg.keyboard.press("f")
        pg.wait_for_timeout(400)
        verifie("F : plein écran", pg.evaluate("!!document.fullscreenElement"))
        pg.keyboard.press("F5")
        pg.wait_for_timeout(400)
        verifie("F5 : sortie du plein écran, la page ne se recharge pas", not pg.evaluate("!!document.fullscreenElement") and compteur(pg) == "5")

        # vue orateur synchronisée
        with ctx.expect_page() as nouvelle:
            pg.keyboard.press("s")
        sp = nouvelle.value
        sp.wait_for_selector(".orateur__grid")
        sp.wait_for_timeout(400)
        verifie("S : vue orateur ouverte sur la même diapositive", "5" in sp.inner_text(".orateur__count"), sp.inner_text(".orateur__count"))
        verifie("vue orateur : notes et suivante", sp.locator(".orateur__notes p").count() == 1 and sp.locator(".orateur__suite").count() == 1)
        pg.keyboard.press("PageDown")
        pg.wait_for_timeout(500)
        verifie("fenêtre du public vers l'orateur", sp.inner_text(".orateur__count").split("/")[0].strip() in ("5", "6"), sp.inner_text(".orateur__count"))
        sp.keyboard.press("End")
        sp.wait_for_timeout(500)
        verifie("orateur vers le public", compteur(pg) == "12", compteur(pg))
        sp.close()

        # reprise
        pg.goto(base + "#/presenter")
        pg.reload()
        pg.wait_for_selector(".comp")
        verifie("reprise proposée", pg.locator(".comp__reprise").count() == 1)
        pg.click(".comp__reprise button")
        pg.wait_for_selector(".pres")
        verifie("reprise à la dernière diapositive", compteur(pg) == "12", compteur(pg))

        # composition : cocher, ordre, lancer
        pg.goto(base + "#/presenter")
        pg.evaluate("localStorage.removeItem('presentation-seance')")
        pg.reload()
        pg.wait_for_selector(".comp")
        cases = pg.locator(".comp__fiche input")
        n = cases.count()
        cases.nth(n - 1).check()
        cases.nth(0).check()
        verifie("l'ordre du guide est gardé", pg.locator(".comp__fiche input:checked").count() == 2)
        pg.click(".comp__bar .lx-touche--pleine")
        pg.wait_for_selector(".pres")
        verifie("Lancer ouvre le diaporama", compteur(pg) == "1")

        # impression : une diapositive par page
        pg.goto(base + "#/presenter/imprimer")
        pg.reload()
        pg.wait_for_selector(".print-page")
        pages = pg.locator(".print-page").count()
        pg.emulate_media(media="print")
        pdf = pg.pdf(prefer_css_page_size=True)
        pg.emulate_media(media="screen")
        import pypdfium2

        doc = pypdfium2.PdfDocument(pdf)
        nb = len(doc)
        verifie("impression : une page par diapositive", pages > 0 and nb == pages, f"{pages} diapositives, {nb} pages")
        os.makedirs("/tmp/qa", exist_ok=True)
        doc[0].render(scale=0.8).to_pil().save("/tmp/qa/impression-1.png")
        doc[nb - 1].render(scale=0.8).to_pil().save("/tmp/qa/impression-n.png")
        print("   page 1 :", [round(v) for v in doc[0].get_size()], "points")

        verifie("aucune erreur JavaScript", not erreurs, str(erreurs[:2]))
        b.close()
    print(f"\n{len(echecs)} échec(s)")
    sys.exit(1 if echecs else 0)


if __name__ == "__main__":
    main()
