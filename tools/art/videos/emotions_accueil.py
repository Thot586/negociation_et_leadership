"""Vidéo pas à pas de la fiche 4 « Les émotions » : à l'accueil, un patient exige de voir le médecin tout de suite.

Scénario : tools/art/videos/emotions_accueil.md. Outils communs : outils.py, gouache.py, appel_saed.py.

Commandes, depuis la racine du dépôt :
  python3 tools/art/videos/emotions_accueil.py                  # les 2 formats, puis public/videos/
  python3 tools/art/videos/emotions_accueil.py --images 5,20    # images fixes à ces secondes, sans vidéo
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
from outils import (horloge, FORMATS, PAPIER, carton, coupe, graine_fixe, largeur, rond,  # noqa: E402
                              sous_titre, texte)
from feutre import ellipse  # noqa: E402
from gouache import FPS, ToileG, bulles_des_gens, lancer, meuble, tenue, une_personne  # noqa: E402

NOM = "emotions-accueil"

base.ETAPES = [("Avant", "Avant : céder à l'intensité"), ("Nommer", "Mettre un mot sur son émotion"),
               ("Son côté", "Voir la situation de son côté"), ("Le besoin", "Demander ce qui compte vraiment"),
               ("La limite", "Garder la limite, proposer")]
base.APRES = "Après : le patient repart rassuré"
ETAPES = base.ETAPES

QUI = dict(camille="camille", patient="visiteur", attente="noa")
CAMILLE = dict(bouche="neutre", sourcils="calmes")
PATIENT_CRIE = dict(geste="parle", sourcils="fronces", bouche="ouverte", tension=True)
PATIENT_INQ = dict(sourcils="inquiets", bouche="ondulee")
PATIENT_CALME = dict(sourcils="calmes", bouche="sourire")
ATTENTE = dict(sourcils="inquiets", bouche="ondulee")


def avec(b, **kw):
    d = dict(b)
    d.update({k_: v for k_, v in kw.items() if v is not None})
    return d


def parle(tau, a, b, ferme="neutre"):
    if a <= tau <= b:
        return "parle" if int((tau - a) * FPS) % 3 != 2 else ferme
    return None


def sc_affiche(tau):
    return dict(plan="large", affiche=True, etape=0, heure=(10, 20), sous_titre="Sous la pression, garder le cap, | et trouver le vrai besoin.",
                personnes={"camille": avec(CAMILLE, bouche="sourire"), "patient": avec(PATIENT_CALME)})


def sc_avant(tau):
    pers, bul = {}, []
    if tau < 6.7:
        pers["camille"] = avec(CAMILLE, sourcils="inquiets", bouche=parle(tau, 3.6, 5.8) or "ondulee")
        pers["patient"] = avec(PATIENT_CRIE, bouche=parle(tau, 0.4, 3.0, "ouverte") or "serree")
        if 0.4 <= tau < 3.4:
            bul.append(("patient", "Je veux voir le médecin|maintenant !", -1))
        if 3.6 <= tau < 6.4:
            bul.append(("camille", "Bon, je vais voir|ce que je peux faire.", 1))
        st = "Un patient sans rendez-vous | exige de voir le médecin." if tau < 3.4 else "Camille, gênée, le fait passer | avant les autres."
        heure = (10, 0)
    else:
        pers["camille"] = avec(CAMILLE, sourcils="inquiets", bouche="ondulee")
        pers["attente"] = avec(ATTENTE)
        st, heure = "Un patient prévu attend | une heure de plus.", (11, 0)
    return dict(plan="large", etape=0, personnes=pers, bulles=bul, sous_titre=st, heure=heure)


def sc_carton(num, titre_, etape):
    return lambda tau: dict(plan="carton", carton=(num, titre_), etape=etape, sous_titre=None)


def sc_e1(tau):
    souffle = tau < 3.2
    cam = avec(CAMILLE, yeux="fermes" if souffle else "ouverts", souffle=souffle, sourcils="calmes", bouche="neutre")
    pat = avec(PATIENT_CRIE, bouche="serree")
    st = "Camille respire lentement." if tau < 3.2 else "Elle se dit : « Je sens | la pression monter. »"
    return dict(plan="rapproche", etape=1, personnes={"camille": cam, "patient": pat}, bulles=[], sous_titre=st, heure=(10, 1))


def sc_e2(tau):
    cam = avec(CAMILLE, sourcils="hauts", bouche=parle(tau, 0.3, 2.4) or "neutre", geste="parle" if tau < 4.6 else "posees")
    pat = avec(PATIENT_INQ if tau > 2.6 else PATIENT_CRIE, bouche="ondulee" if tau > 2.6 else "serree")
    bul = [("camille", "Vous êtes très inquiet.", 1)] if 0.3 <= tau < 4.6 else []
    st = "Voir la situation | du côté du patient." if tau < 3.2 else "Dire ce qu'il ressent, | sans céder."
    return dict(plan="rapproche", etape=2, personnes={"camille": cam, "patient": pat}, bulles=bul, sous_titre=st, heure=(10, 2))


def sc_e3(tau):
    cam = avec(CAMILLE, sourcils="hauts", bouche=parle(tau, 0.3, 2.8) or "neutre", geste="parle" if tau < 3.2 else "posees")
    pat = avec(PATIENT_INQ, bouche=parle(tau, 3.4, 6.2, "ondulee") or "ondulee")
    bul = []
    if 0.3 <= tau < 3.2:
        bul.append(("camille", "Qu'est-ce qui compte le plus|pour vous, là, maintenant ?", 1))
    if 3.4 <= tau:
        bul.append(("patient", "Le résultat de ma prise de sang.|Personne ne me rappelle.", -1))
    st = "Demander ce qui compte vraiment." if tau < 3.6 else "Le vrai besoin : | un résultat."
    return dict(plan="rapproche", etape=3, personnes={"camille": cam, "patient": pat}, bulles=bul, sous_titre=st, heure=(10, 3))


def sc_e4(tau):
    cam = avec(CAMILLE, sourcils="calmes", bouche=parle(tau, 0.3, 6.6) or "sourire", geste="parle")
    pat = avec(PATIENT_INQ if tau < 4.0 else PATIENT_CALME, bouche="ondulee" if tau < 4.0 else "neutre")
    bul = []
    if 0.3 <= tau < 3.7:
        bul.append(("camille", "Le médecin consulte|jusqu'à midi.", 1))
    if 3.8 <= tau:
        bul.append(("camille", "Je peux vérifier si le résultat|est arrivé.", 1))
    st = "Garder la limite : le médecin | consulte jusqu'à midi." if tau < 3.8 else "Proposer ce qui est possible."
    return dict(plan="rapproche", etape=4, personnes={"camille": cam, "patient": pat}, bulles=bul, sous_titre=st, heure=(10, 4))


def sc_apres(tau):
    pers = {"camille": avec(CAMILLE, bouche="sourire"), "patient": avec(PATIENT_CALME, bouche="sourire" if tau > 1.0 else "neutre")}
    bul = [("camille", "Il est arrivé. Le médecin|vous l'écrit aujourd'hui.", 1)] if tau < 3.2 else [("patient", "Merci.", -1)]
    st = "Le résultat est arrivé, | normal." if tau < 3.0 else "Le patient repart rassuré."
    return dict(plan="large", etape=5, personnes=pers, bulles=bul, sous_titre=st, heure=(10, 20))


def sc_fin(tau):
    return dict(plan="fin", etape=5, sous_titre=None)


SCENES = [
    ("affiche", 3.5, sc_affiche),
    ("avant", 10.0, sc_avant),
    ("c1", 2.0, sc_carton("Étape 1", "Mettre un mot sur son émotion", 1)),
    ("e1", 6.5, sc_e1),
    ("c2", 2.0, sc_carton("Étape 2", "Voir la situation de son côté", 2)),
    ("e2", 6.5, sc_e2),
    ("c3", 2.0, sc_carton("Étape 3", "Demander ce qui compte vraiment", 3)),
    ("e3", 7.5, sc_e3),
    ("c4", 2.0, sc_carton("Étape 4", "Garder la limite, proposer", 4)),
    ("e4", 7.5, sc_e4),
    ("apres", 6.0, sc_apres),
    ("fin", 6.5, sc_fin),
]
CARTON_FOND = {"c1": "e1", "c2": "e2", "c3": "e3", "c4": "e4"}


def debuts():
    d, t = {}, 0.0
    for nom, duree, _ in SCENES:
        d[nom] = t
        t += duree
    return d, t


def etat(i, fmt_nom):
    tau_g = i / FPS
    d, _ = debuts()
    nom, duree, f = SCENES[-1]
    for n, du, fn in SCENES:
        if tau_g < d[n] + du:
            nom, duree, f = n, du, fn
            break
    st = f(tau_g - d[nom])
    if st["plan"] == "carton":   # le carton se pose sur la première image de l'étape qui suit
        fond = next(fn for n, _, fn in SCENES if n == CARTON_FOND[nom])(0.0)
        fond.update(carton=st["carton"], etape=st["etape"], sous_titre=None, bulles=[])
        st = fond
    st["scene"] = nom
    return st


# ====================================================================== dessin

def plan_accueil(t, fmt, st):
    """L'accueil : Camille debout derrière le comptoir, le patient devant, la porte du cabinet, l'horloge."""
    y0, W, w = fmt.scene[0], fmt.W, 3.0
    if fmt.nom == "large":
        e, sol, xs, xc = .272, 583, dict(camille=500, patient=850, attente=900), 440
        tb, haut0, pas_l, zone = 21, y0 + 14, 60, (200, W - 24)
        base.porte_poste(t, 1040, 1206, y0 + 74, sol - 6, w)
        horloge(t, 110, y0 + 96, 40, st["heure"], w)
    else:
        e, sol, xs, xc = .268, 896, dict(camille=226, patient=566, attente=566), 190
        tb, haut0, pas_l, zone = 23, y0 + 210, 88, (24, W - 24)
        if not st.get("affiche"):
            horloge(t, W - 90, y0 + 92, 46, st["heure"], w)
    tetes, pers = {}, st["personnes"]
    for q in ("camille", "attente", "patient"):
        if q in pers:
            tetes[q] = une_personne(t, tenue(dict(qui=QUI[q], **pers[q]), "debout"), xs[q], sol, e, 1 if q == "camille" else -1)
        if q == "camille":
            meuble(t, "comptoir", xc, sol, e)
    bulles_des_gens(t, [(QUI[q], txt.replace("|", " "), tetes[q]) for q, txt, _ in st.get("bulles", []) if q in tetes], haut0, pas_l, zone, tb)


def affiche(t, fmt):
    with graine_fixe(t, 51):
        if fmt.nom == "large":
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 128), (0, 128)]), PAPIER))
            texte(t, 48, 70, "Les émotions", 50, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 20, 700) + 34
            x = 48 + largeur("Les émotions", 50, 800, titre=True) + 26
            t.piece(rond((x, 38, x + lw, 76), 18), "ciel", w=2.0)
            texte(t, x + lw / 2, 64, "Vidéo pas à pas", 20, 700, "middle")
            texte(t, 50, 108, "À l'accueil d'une consultation, un patient en colère. Cas fictif.", 22, 500)
        else:
            t.couches.append(("papier", np.array([(0, 0), (fmt.W, 0), (fmt.W, 250), (0, 250)]), PAPIER))
            texte(t, 36, 82, "Les émotions", 56, 800, titre=True)
            lw = largeur("Vidéo pas à pas", 24, 700) + 40
            t.piece(rond((36, 120, 36 + lw, 164), 21), "ciel", w=2.2)
            texte(t, 36 + lw / 2, 150, "Vidéo pas à pas", 24, 700, "middle")
            texte(t, 60 + lw, 150, "Cas fictif", 24, 500)


PREUVES_FIN = ["Mettre un mot sur son émotion : des expériences, niveau C.",
               "Voir la situation de son côté : avis de praticiens, niveau D.",
               "Ne pas céder à l'intensité, chercher le besoin : avis de praticiens, niveau D."]


def carte_fin(t, fmt, st):
    with graine_fixe(t, 61):
        if fmt.nom == "large":
            texte(t, 60, 78, "Les émotions", 42, 800, titre=True)
            ts, y, x = 27, 150, 60
            for i in range(1, 5):
                yy = y + (i - 1) * 50
                t.piece(ellipse(x + 20, yy - ts * 0.34, 19, 19, n=20), "ciel", w=2.0)
                texte(t, x + 20, yy - ts * 0.34 + 9, str(i), 24, 800, "middle")
                texte(t, x + 56, yy, ETAPES[i][1] + ".", ts, 600)
            yb = 362
            t.piece([(40, yb), (fmt.W - 40, yb), (fmt.W - 40, yb + 96), (40, yb + 96)], "sauge", w=2.2, lisse=False)
            texte(t, 64, yb + 40, "Céder à l'intensité ne règle rien.", 27, 800)
            texte(t, 64, yb + 78, "Le calme garde la limite, la question trouve le besoin.", 24, 500)
            for j, l in enumerate(PREUVES_FIN):
                texte(t, 60, 514 + j * 34, l, 22, 600)
            texte(t, fmt.W - 60, 676, "Cas fictif", 23, 700, "end")
        else:
            texte(t, 36, 86, "Les émotions", 50, 800, titre=True)
            ts, y, x = 32, 172, 36
            for i in range(1, 5):
                t.piece(ellipse(x + 23, y - ts * 0.34, 22, 22, n=20), "ciel", w=2.0)
                texte(t, x + 23, y - ts * 0.34 + 10, str(i), 27, 800, "middle")
                lignes = coupe(ETAPES[i][1] + ".", ts, fmt.W - x - 74, 600)
                for j, l in enumerate(lignes):
                    texte(t, x + 62, y + j * ts * 1.18, l, ts, 600)
                y += len(lignes) * ts * 1.18 + 16
            yb = y
            lignes = ["Céder à l'intensité", "ne règle rien."]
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
    if plan in ("large", "rapproche"):
        plan_accueil(t, fmt, st)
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
