import os

KOTIHAKEMISTO = os.path.realpath(
    os.path.join(os.path.dirname(__file__), "..", "koti")
)

NYKYISET_HAKEMISTOT = {}

def alusta_kotihakemisto(kayttaja):
    kotipolku = os.path.join(KOTIHAKEMISTO, kayttaja)

    os.makedirs(kotipolku, exist_ok=True)

    for kansio in ["Documents", "Downloads", "Programs"]:
        os.makedirs(os.path.join(kotipolku, kansio), exist_ok=True)

    return os.path.realpath(kotipolku)

def hae_nykyinen_hakemisto(kayttaja):
    if kayttaja not in NYKYISET_HAKEMISTOT:
        NYKYISET_HAKEMISTOT[kayttaja] = alusta_kotihakemisto(kayttaja)

    return NYKYISET_HAKEMISTOT[kayttaja]

def hae_polku(polku, kayttaja):
    kotipolku = alusta_kotihakemisto(kayttaja)

    if polku.startswith("/"):
        kohde = os.path.join(kotipolku, polku.lstrip("/"))
    else:
        kohde = os.path.join(hae_nykyinen_hakemisto(kayttaja), polku)

    return os.path.realpath(kohde)

def tarkista_polku(polku, kayttaja):
    kotipolku = alusta_kotihakemisto(kayttaja)
    kohde = hae_polku(polku, kayttaja)

    try:
        return os.path.commonpath([kotipolku, kohde]) == kotipolku
    except ValueError:
        return False

def aseta_nykyinen_hakemisto(polku, kayttaja):
    if not tarkista_polku(polku, kayttaja):
        return False

    kohde = hae_polku(polku, kayttaja)

    if not os.path.isdir(kohde):
        return False

    NYKYISET_HAKEMISTOT[kayttaja] = kohde
    return True
