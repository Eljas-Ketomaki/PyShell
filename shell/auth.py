import sys
import json
import hashlib
import secrets
import hmac

from pathlib import Path
from getpass import getpass

# Käyttäjätietokannan sijainti
KAYTTAJA_TIEDOSTO = (
    Path(__file__).resolve().parent.parent
    / "config"
    / "users.json"
)

# Salasanan tiivistämisen asetukset
TIIVISTE_ALGORITMI = "sha256"
TIIVISTE_KIERROKSET = 600_000

def lue_salasana(kehote):
    if sys.stdin.isatty():
        return getpass(kehote)
    return input(kehote)

def lataa_kayttajat():
    """Lataa käyttäjät JSON-tiedostosta."""

    KAYTTAJA_TIEDOSTO.parent.mkdir(parents=True, exist_ok=True)

    if not KAYTTAJA_TIEDOSTO.exists():
        tallenna_kayttajat({})
        return {}

    with open(KAYTTAJA_TIEDOSTO, "r", encoding="utf-8") as tiedosto:
        return json.load(tiedosto)

def tallenna_kayttajat(kayttajat):
    """Tallentaa käyttäjät JSON-tiedostoon."""

    KAYTTAJA_TIEDOSTO.parent.mkdir(parents=True, exist_ok=True)

    with open(KAYTTAJA_TIEDOSTO, "w", encoding="utf-8") as tiedosto:
        json.dump(kayttajat, tiedosto, indent=4, ensure_ascii=False)

def tiivista_salasana(salasana, suola=None):
    """Luo salasanasta turvallisen tiivisteen."""

    if suola is None:
        suola = secrets.token_bytes(32)

    salasanatiiviste = hashlib.pbkdf2_hmac(
        TIIVISTE_ALGORITMI,
        salasana.encode("utf-8"),
        suola,
        TIIVISTE_KIERROKSET
    )

    return {
        "suola": suola.hex(),
        "tiiviste": salasanatiiviste.hex(),
        "kierrokset": TIIVISTE_KIERROKSET
    }

def tarkista_salasana(salasana, tallennetut_tiedot):
    """Tarkistaa salasanan oikeellisuuden."""

    suola = bytes.fromhex(tallennetut_tiedot["suola"])

    salasanatiiviste = hashlib.pbkdf2_hmac(
        TIIVISTE_ALGORITMI,
        salasana.encode("utf-8"),
        suola,
        tallennetut_tiedot["kierrokset"]
    )

    return hmac.compare_digest(
        salasanatiiviste.hex(),
        tallennetut_tiedot["tiiviste"]
    )

def todenna_kayttaja(kayttajatunnus, salasana):
    """Tarkistaa käyttäjätunnuksen ja salasanan."""

    kayttajat = lataa_kayttajat()

    if kayttajatunnus not in kayttajat:
        return False

    return tarkista_salasana(
        salasana,
        kayttajat[kayttajatunnus]
    )

def lisaa_kayttaja(nykyinen_kayttaja, kayttajatunnus, salasana):
    """Luo uuden käyttäjän. Vain root saa käyttää tätä."""

    # Try except toimis tässä myös
    if nykyinen_kayttaja != "root":
        raise PermissionError("Vain root voi luoda käyttäjiä.")

    if not kayttajatunnus or len(kayttajatunnus) > 32:
        raise ValueError("Virheellinen käyttäjätunnus.")

    if not all(merkki.isalnum() or merkki in "_-" for merkki in kayttajatunnus):
        raise ValueError("Käyttäjätunnuksessa saa olla vain kirjaimia, numeroita, _ ja -.")

    if not salasana:
        raise ValueError("Salasana ei voi olla tyhjä.")

    kayttajat = lataa_kayttajat()

    if kayttajatunnus in kayttajat:
        raise ValueError("Käyttäjä on jo olemassa.")

    kayttajat[kayttajatunnus] = tiivista_salasana(salasana)

    tallenna_kayttajat(kayttajat)

def poista_kayttaja(nykyinen_kayttaja, kayttajatunnus):
    """Poistaa käyttäjän. Vain root saa käyttää tätä."""

    if nykyinen_kayttaja != "root":
        raise PermissionError("Vain root voi poistaa käyttäjiä.")

    if kayttajatunnus == "root":
        raise PermissionError("Root-käyttäjää ei voi poistaa.")

    kayttajat = lataa_kayttajat()

    if kayttajatunnus not in kayttajat:
        raise ValueError("Käyttäjää ei löydy.")

    del kayttajat[kayttajatunnus]

    tallenna_kayttajat(kayttajat)

def hae_kayttajat():
    """Palauttaa listan käyttäjätunnuksista."""

    kayttajat = lataa_kayttajat()
    return sorted(kayttajat.keys())

def alusta_root():
    """Luo ensimmäisen root-käyttäjän."""

    kayttajat = lataa_kayttajat()

    if kayttajat:
        return

    print("PyShell: Ensimmäisen root-käyttäjän luominen")

    while True:
        salasana = lue_salasana("Root-salasana: ")
        vahvistus = lue_salasana("Vahvista salasana: ")

        if not salasana:
            print("Salasana ei voi olla tyhjä.")
            continue

        if salasana != vahvistus:
            print("Salasanat eivät täsmää.")
            continue

        kayttajat["root"] = tiivista_salasana(salasana)
        tallenna_kayttajat(kayttajat)

        print("Root-käyttäjä luotu!")
        break
