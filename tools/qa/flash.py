"""Thème sombre : filme la navigation et cherche une image nettement plus claire que ses voisines.

Un éclair blanc trahit un fond qui passe par le clair pendant une transition,
un thème appliqué trop tard, ou une vue qui se dessine avant ses styles.

Usage :
  python3 flash.py --url http://localhost:4173/ --theme "theme:sombre" --touches 14 \\
    --clics 'a[href="#tableau"];.acc__btn;a[href="#glossaire"]'
Besoin : ffmpeg, Pillow.
"""
import argparse
import glob
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageStat
from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(__file__))
from commun import adresse, lancer  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://localhost:4173/")
    ap.add_argument("--theme", default="", help="clé:valeur sombre du stockage local, si le site retient le thème ainsi")
    ap.add_argument("--touches", type=int, default=14, help="nombre d'appuis sur →, suivis de 4 appuis sur ←")
    ap.add_argument("--clics", default="", help="sélecteurs à cliquer ensuite, séparés par ;")
    ap.add_argument("--seuil", type=float, default=12, help="écart de luminance moyenne qui signale un éclair")
    a = ap.parse_args()
    out = tempfile.mkdtemp(prefix="flash_")
    with sync_playwright() as p:
        b = lancer(p)
        ctx = b.new_context(viewport={"width": 1280, "height": 720}, color_scheme="dark",
                            record_video_dir=out, record_video_size={"width": 640, "height": 360})
        page = ctx.new_page()
        page.goto(adresse(a.url, ""))
        if a.theme:
            cle, val = a.theme.split(":")
            page.evaluate(f"localStorage.setItem('{cle}', '{val}')")
            page.reload()
        page.wait_for_timeout(800)
        for k in ["ArrowRight"] * a.touches + ["ArrowLeft"] * 4:
            page.keyboard.press(k)
            page.wait_for_timeout(450)
        for sel in [s for s in a.clics.split(";") if s]:
            try:
                page.locator(sel).first.click(timeout=3000)
                page.wait_for_timeout(500)
            except Exception as e:  # un sélecteur absent ne bloque pas le reste
                print("ignoré :", sel, str(e).splitlines()[0])
        ctx.close()
        b.close()
    vid = glob.glob(f"{out}/*.webm")[0]
    subprocess.run(["ffmpeg", "-loglevel", "error", "-i", vid, "-vf", "fps=25", f"{out}/fr_%04d.png"], check=True)
    frames = sorted(glob.glob(f"{out}/fr_*.png"))
    lum = [ImageStat.Stat(Image.open(f).convert("L")).mean[0] for f in frames]
    pics = [(i, round(lum[i - 1], 1), round(lum[i], 1), round(lum[i + 1], 1))
            for i in range(1, len(lum) - 1) if lum[i] - max(lum[i - 1], lum[i + 1]) > a.seuil]
    print(f"{len(frames)} images, luminance de {round(min(lum), 1)} à {round(max(lum), 1)}")
    if pics:
        print(f"✗ {len(pics)} éclair(s), image et luminances avant, pendant, après : {pics[:10]}")
        print(f"   images gardées dans {out}")
    else:
        print("✓ aucun éclair")
        shutil.rmtree(out, ignore_errors=True)
    sys.exit(1 if pics else 0)


if __name__ == "__main__":
    main()
