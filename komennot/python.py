import subprocess
import sys
import os
from shell.polut import hae_polku, tarkista_polku

def suorita_python(osat, kayttaja):
    if len(osat) < 2:
        print("Käyttö: python <tiedosto.py> [argumentit]")
        return

    if not tarkista_polku(osat[1], kayttaja):
        print("Pääsy estetty.")
        return

    tiedosto = hae_polku(osat[1], kayttaja)

    if not os.path.isfile(tiedosto):
        print(f"Tiedostoa ei löydy: {osat[1]}")
        return

    if not tiedosto.endswith(".py"):
        print("Vain .py-tiedostoja voidaan suorittaa.")
        return

    try:
        tulos = subprocess.run(
            [sys.executable, str(tiedosto), *osat[2:]],
            cwd=os.path.dirname(tiedosto)
        )

        if tulos.returncode != 0:
            print(f"Ohjelma päättyi virhekoodiin {tulos.returncode}.")

    except OSError as virhe:
        print(f"Suoritusvirhe: {virhe}")
