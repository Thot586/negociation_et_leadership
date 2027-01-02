"""Vidéo pas à pas de la fiche 11 « Tenir sous pression » : le client pressé, une heure précise, une réponse avec sa raison.

Scénario : tools/art/videos/client_presse.md. Outils communs : outils.py, gouache.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/client_presse.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/client_presse.py --images 5,20    # images fixes à ces secondes, sans vidéo
"""
from __future__ import annotations

import os
import sys

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
ART = os.path.dirname(ICI)
sys.path.insert(0, ART)
sys.path.insert(0, ICI)

import appel_saed as base  # noqa: E402
from outils import (clavier, horloge, FORMATS, PAPIER, carton, coupe, coupe_egale, graine_fixe, largeur, rond,  # noqa: E402
                              sous_titre, texte)
from feutre import ellipse  # noqa: E402
from gouache import FPS, ToileG, au_bureau, bulles_des_gens, lancer, tenue, une_personne  # noqa: E402
from objets import CM  # noqa: E402

NOM = "client-presse"

base.ETAPES = [("Avant", "Avant : signer dans l'urgence"), ("Une heure", "Donner une heure précise"),
               ("Sa feuille", "Relire sa feuille"), ("À deux", "Relire à deux"), ("Sa raison", "Répondre, avec sa raison")]
base.APRES = "Après : signé, avec un plafond"
ETAPES = base.ETAPES

# Ce que montre l'écran de Sam : en-tête, heure, couleur de l'en-tête, lignes, lignes surlignées
ECRANS = {
    "mail": ("De : le client", "18:02", "peche", ["Signez ce soir,", "sinon je vais ailleurs."], ()),
    "signe": ("Contrat de service", "22:14", "gris", ["Article 7 : pénalités de retard.", "Lu et approuvé.", "Signé : Sam"], ()),
    "facture": ("De : le client", "", "peche", ["Facture : retard de 2 jours.", "Pénalité : 20 000 €."], (1,)),
    "heure": ("À : le client", "18:20", "ciel", ["Je tiens à ce contrat.", "Je vous réponds demain à 10 h."], ()),
    "clause": ("Contrat, article 7", "", "gris", ["Pénalité de retard :", "10 000 € par jour,", "sans plafond."], (1, 2)),
    "raison": ("À : le client", "10:00", "ciel", ["Tout me convient, sauf la pénalité.", "Je propose un plafond :",
                                                  "un retard ne doit pas couler l'entreprise."], ()),
    "accord": ("De : le client", "11:40", "sauge", ["D'accord pour le plafond.", "Je signe à midi."], ()),
}
FEUILLE = [("But", "un contrat de 2 ans"), ("Seuil", "une pénalité plafonnée"), ("Sans accord", "2 autres clients en vue")]

SCENES = [
    ("affiche", 3.5, "bureau", 0, None, [(0, 3.5, "Le client presse. | La décision reste à Sam.")]),
    ("avant", 10.0, "bureau", 0, None, [(0, 3.4, "18 h : le client exige | une signature ce soir."),
                                        (3.4, 6.7, "Sous pression, Sam signe | sans relire la pénalité."),
                                        (6.7, 10.0, "Trois mois plus tard, un retard | de deux jours coûte 20 000 euros.")]),
    ("c1", 2.0, "bureau", 1, ("Étape 1", "Donner une heure précise"), []),
    ("e1", 6.5, "bureau", 1, None, [(0, 3.2, "Donner une heure précise | pour répondre."),
                                    (3.2, 6.5, "Pressé, chacun raisonne | avec des raccourcis.")]),
    ("c2", 2.0, "bureau", 2, ("Étape 2", "Relire sa feuille"), []),
    ("e2", 6.5, "bureau", 2, None, [(0, 3.2, "Relire sa feuille : but, seuil, | plan sans accord."),
                                    (3.2, 6.5, "Ne pas céder | pour calmer la tension.")]),
    ("c3", 2.0, "bureau", 3, ("Étape 3", "Relire à deux"), []),
    ("e3", 7.0, "bureau", 3, None, [(0, 3.5, "Relire à deux, | avant de s'engager."),
                                    (3.5, 7.0, "L'associée repère | la clause coûteuse.")]),
    ("c4", 2.0, "bureau", 4, ("Étape 4", "Répondre, avec sa raison"), []),
    ("e4", 7.0, "bureau", 4, None, [(0, 3.5, "À 10 h, Sam répond, | comme promis."),
                                    (3.5, 7.0, "Une décision difficile, | avec sa raison.")]),
    ("apres", 6.0, "bureau", 5, None, [(0, 3.0, "Le client accepte | une pénalité plafonnée."),
                                       (3.0, 6.0, "Il signe à midi.")]),
    ("fin", 6.5, "fin", 5, None, []),
]


def debuts():
    d, t = {}, 0.0
    for nom, duree, *_ in SCENES:
        d[nom] = t
        t += duree
    return d, t


def etat(i, fmt_nom):
    tau_g = i / FPS
    d, _ = debuts()
    nom = SCENES[-1][0]
    for n, duree, *_ in SCENES:
        if tau_g < d[n] + duree:
            nom = n
            break
    _, duree, plan, etape, carton_, sts = next(s for s in SCENES if s[0] == nom)
    tau = tau_g - d[nom]
    st = dict(plan=plan, etape=etape, carton=carton_, affiche=(nom == "affiche"), sous_titre=None)
    for a, b, txt in sts:
        if a <= tau < b:
            st["sous_titre"] = txt
    parle = "parle" if int(tau * 6) % 2 == 0 else "neutre"
    sam = dict(regard=0.6, regard_y=0.0, sourcils="calmes", bouche="neutre", tension=False, souffle=False)
    assoc = None
    bulles = {}
    ecran, heure, jour, feuille = "accord", (12, 0), "Mardi, midi", True
    if nom in ("affiche", "apres"):
        sam.update(bouche="grand_sourire" if nom == "affiche" or tau > 1.0 else "sourire")
    elif nom == "avant":
        feuille = False
        if tau < 3.4:
            ecran, heure, jour = "mail", (18, 0), "Lundi, 18 h"
            sam.update(sourcils="inquiets", bouche="serree", tension=True, geste="serrees")
        elif tau < 6.7:
            ecran, heure, jour = "signe", (22, 15), "Lundi, 22 h"
            sam.update(sourcils="inquiets", bouche=parle if tau < 5.2 else "serree", tension=True)
            if tau < 5.4:
                bulles["sam"] = "Bon, je signe."
        else:
            ecran, heure, jour = "facture", (10, 0), "Trois mois plus tard"
            sam.update(sourcils="inquiets", bouche="triste")
    elif nom in ("c1", "e1"):
        feuille = False
        ecran, heure, jour = ("mail", (18, 5), "Lundi, 18 h") if nom == "c1" or tau < 1.2 else ("heure", (18, 20), "Lundi, 18 h")
        sam.update(sourcils="calmes", bouche="neutre")
    elif nom in ("c2", "e2"):
        ecran, heure, jour = "heure", (19, 0), "Lundi, 19 h"
        crispe = nom == "c2" or tau < 3.2
        sam.update(regard=0.9, regard_y=-0.5, sourcils="inquiets" if crispe else "calmes", bouche="serree" if crispe else "neutre",
                   tension=crispe, souffle=(not crispe and tau < 5.0))
    elif nom in ("c3", "e3"):
        ecran, heure, jour = "clause", (20, 0), "Lundi, 20 h"
        assoc = dict(regard=0.7, sourcils="calmes", bouche="neutre")
        if nom == "e3":
            if tau < 3.5:
                assoc.update(sourcils="hauts", bouche=parle if tau > 0.6 else "neutre", montre=tau > 0.6)
                if tau > 0.6:
                    bulles["assoc"] = "Cette pénalité n'a pas de plafond."
            else:
                sam.update(regard=-0.6, bouche=parle if tau < 5.5 else "sourire")
                bulles["sam"] = "Je la discute demain."
    elif nom in ("c4", "e4"):
        ecran, heure, jour = "raison", (10, 0), "Mardi, 10 h"
        sam.update(sourcils="calmes", bouche="neutre")
    st.update(sam=sam, assoc=assoc, bulles=bulles, ecran=ecran, heure=heure, jour=jour, feuille=feuille)
    return st


# ====================================================================== dessin

def ecran(t, x0, y0, x1, y1, cle, taille, w, socle=None):
    """L'écran de Sam : en-tête coloré (qui écrit, à quelle heure), puis le message ; un pied posé sur le bureau."""
    entete, heure, couleur, lignes, surligne = ECRANS[cle]
    cx = (x0 + x1) / 2
    if socle is not None:
        t.piece([(cx - 16, y1), (cx + 16, y1), (cx + 16, socle - 8), (cx - 16, socle - 8)], "gris", w=w * 0.7, lisse=False)
        t.piece([(cx - 0.18 * (x1 - x0), socle - 10), (cx + 0.18 * (x1 - x0), socle - 10), (cx + 0.18 * (x1 - x0), socle),
                 (cx - 0.18 * (x1 - x0), socle)], "gris", w=w * 0.7, lisse=False)
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "gris", w=w * 0.9, lisse=False)
    m = 10
    t.piece([(x0 + m, y0 + m), (x1 - m, y0 + m), (x1 - m, y1 - m), (x0 + m, y1 - m)], "#FFFFFF", w=w * 0.5, lisse=False)
    hb = taille * 1.9
    t.piece([(x0 + m, y0 + m), (x1 - m, y0 + m), (x1 - m, y0 + m + hb), (x0 + m, y0 + m + hb)], couleur, w=w * 0.5, lisse=False)
    with graine_fixe(t, 41):
        texte(t, x0 + m + 14, y0 + m + hb * 0.66, entete, taille * 0.9, 700)
        if heure:
            texte(t, x1 - m - 14, y0 + m + hb * 0.66, heure, taille * 0.9, 600, "end")
        y = y0 + m + hb + taille * 1.6
        for k_, l in enumerate(lignes):
            for sous in coupe(l, taille, x1 - x0 - 2 * m - 36, 600):
                if k_ in surligne:
                    lw = largeur(sous, taille, 700)
                    t.piece([(x0 + m + 14, y - taille * 1.0), (x0 + m + 26 + lw, y - taille * 1.0), (x0 + m + 26 + lw, y + taille * 0.34),
                             (x0 + m + 14, y + taille * 0.34)], "peche", w=1.0, lisse=False, encre=False)
                texte(t, x0 + m + 20, y, sous, taille, 700 if k_ in surligne else 600)
                y += taille * 1.32
        if cle == "signe":
            # une signature manuscrite, au feutre
            ys, xs = y + taille * 0.2, x0 + m + 24
            pts = [(xs + q * 9, ys - 10 * np.sin(q * 1.3) - (q % 3) * 2) for q in range(14)]
            t.trait(pts, w=2.0, tremble=0.4)


def feuille_mur(t, x0, y0, x1, y1, taille, w):
    """La feuille de préparation, punaisée au mur au-dessus du bureau."""
    t.piece([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "#FFFFFF", w=w * 0.8, lisse=False)
    t.piece(ellipse((x0 + x1) / 2, y0 + 1, 7, 7, n=16), "peche", w=1.6)
    with graine_fixe(t, 43):
        texte(t, x0 + 14, y0 + taille * 1.7, "Ma feuille", taille, 800)
        y = y0 + taille * 3.2
        for lab, val in FEUILLE:
            texte(t, x0 + 14, y, lab + " :", taille * 0.9, 800)
            y += taille * 1.15
            for sous in coupe(val, taille * 0.9, x1 - x0 - 28, 600):
                texte(t, x0 + 14, y, sous, taille * 0.9, 600)
                y += taille * 1.15
            y += taille * 0.45


def pendule(t, cx, cy, r, st, taille, w):
    horloge(t, cx, cy, r, st["heure"], w)
    with graine_fixe(t, 45):
        for j, l in enumerate(coupe_egale(st["jour"], taille, 136, 700)):
            texte(t, cx, cy + r + taille * (1.3 + 1.2 * j), l, taille, 700, "middle")


def scene_bureau(t, fmt, st):
    """Sam assis au bout de son bureau, corps entier, face à l'écran ; l'associée debout derrière sa chaise."""
    y0, W, w = fmt.scene[0], fmt.W, 3.0
    if fmt.nom == "large":
        e, sol, xs, xa, tb, haut, zone = .300, 583, 880, 1130, 22, y0 + 8, (24, W - 24)
        if st["feuille"]:
            feuille_mur(t, 30, y0 + 64, 276, y0 + 300, 20, w)
        if not st["affiche"]:
            pendule(t, 352, y0 + 72, 32, st, 17, w)
        ecr = (424, y0 + 52, 766, y0 + 286, 19)
    else:
        e, sol, xs, xa, tb, haut, zone = .262, 896, 462, 634, 23, y0 + 336, (24, W - 24)
        if not st["affiche"]:
            if st["feuille"]:
                feuille_mur(t, 24, y0 + 22, 384, y0 + 318, 23, w)
            horloge(t, W - 74, y0 + 82, 44, st["heure"], w)
            with graine_fixe(t, 45):
                texte(t, W - 24, y0 + 82 + 44 + 30, st["jour"], 22, 700, "end")
        ecr = (36, y0 + 372, 372, y0 + 580, 18)
    tetes = {}
    if st["assoc"]:
        a_ = dict(qui="associee", **st["assoc"])
        a_["geste"] = "montre" if a_.pop("montre", False) else "posees"
        tetes["associee"] = une_personne(t, tenue(a_, "debout"), xa, sol, e, -1)

    def sur_bureau(t_, x0, x1, yc, b, R):
        u = R * CM
        ecran(t_, *ecr[:4], st["ecran"], ecr[4], w, socle=yc)
        clavier(t_, x1 - 52 * u, x1 - 12 * u, yc + .5 * b, R, w)

    tetes["sam"] = au_bureau(t, dict(qui="sam", **st["sam"]), xs, sol, e, -1, sur_bureau)
    noms = dict(assoc="associee", sam="sam")
    for q in ("assoc", "sam"):
        if q in st["bulles"]:
            etroit = q == "assoc" and fmt.nom != "large"     # à droite de la feuille, au-dessus de sa tête
            if q == "sam" and (fmt.nom == "large" or not st["feuille"]):
                zone = (ecr[2] + 12, W - 24)                 # à droite de l'écran : son en-tête reste lisible
            bulles_des_gens(t, [(noms[q], st["bulles"][q], tetes[noms[q]])], y0 + 236 if etroit else haut - (58 if fmt.nom != "large" and not st["feuille"] else 0), 0, (408, W - 24) if etroit else zone, tb,
                            equilibre=etroit)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, "Tenir sous pression", 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur("Tenir sous pression", 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "Un client pressé, dans une jeune entreprise. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Tenir sous", 56, 800, titre=True)
            texte(t, 36, 146, "pression", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 172, 36 + lw, 216), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 202, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 202, "Cas fictif", 24, 500)


PREUVES_FIN = ["Une heure précise : sous pression du temps, des accords moins bons, niveau B.",
               "Ne pas céder pour calmer : l'anxiété fait demander moins, niveau B.",
               "Une décision avec sa raison : une méta-analyse, niveau A.",
               "Relire à deux : avis de praticiens, niveau D."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Tenir sous pression", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Le client presse. La décision reste à Sam.", 27, 800)
            texte(t, 64, yb + 78, "Une heure précise, sa feuille, un second regard, une raison.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 506 + j * 32, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
            ecran(t, 880, 118, 1220, 330, "accord", 19, 2.6)
        else:
            texte(t, 36, 86, "Tenir sous", 50, 800, titre=True)
            texte(t, 36, 146, "pression", 50, 800, titre=True)
            ts, y, x = 32, 222, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Le client presse.", "La décision reste à Sam."]
            hb = 34 + len(lignes) * 44
            t.piece([(24, yb), (fmt.W - 24, yb), (fmt.W - 24, yb + hb), (24, yb + hb)], "sauge", w=2.2, lisse=False)
            for j, l in enumerate(lignes):
                texte(t, 48, yb + 50 + j * 44, l, 32, 800)
            y = yb + hb + 48
            for l0 in PREUVES_FIN:
                for l in coupe(l0, 28, fmt.W - 72, 600):
                    texte(t, 36, y, l, 28, 600)
                    y += 35
                y += 8
            texte(t, 36, 1250, "Cas fictif", 32, 700)


def dessiner(fmt_nom, st, graine):
    fmt = FORMATS[fmt_nom]
    t = ToileG(fmt.W, fmt.H, seed=graine)
    plan = st["plan"]
    if plan == "bureau":
        scene_bureau(t, fmt, st)
    elif plan == "fin":
        carte_fin(t, fmt, st)
    if st.get("carton"):
        carton(t, fmt, *st["carton"])
    if plan != "fin":
        if st.get("affiche"):
            sous_titre(t, fmt, st.get("sous_titre"))
            affiche(t, fmt)
        else:
            base.barre(t, fmt, st["etape"])
            sous_titre(t, fmt, st.get("sous_titre"))
    return t


if __name__ == "__main__":
    lancer(sys.modules[__name__])
