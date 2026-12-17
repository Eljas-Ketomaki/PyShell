import os

from shell.polut import hae_nykyinen_hakemisto, hae_polku


def hae_kehote(kayttaja):
    koti = hae_polku("/", kayttaja)
    nykyinen = hae_nykyinen_hakemisto(kayttaja)

    suhteellinen = os.path.relpath(nykyinen, koti)

    if suhteellinen == ".":
        polku = "/"
    else:
        polku = "/" + suhteellinen.replace(os.sep, "/")

    return f"{kayttaja}@pyshell:{polku}$ "
