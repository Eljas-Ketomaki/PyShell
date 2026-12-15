import subprocess
import sys
import os

def suorita_python(osat):
    if len(osat) < 2:
        print("Käyttö: python <tiedosto.py> [argumentit]")
        return

    tiedosto = os.path.abspath(osat[1])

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
