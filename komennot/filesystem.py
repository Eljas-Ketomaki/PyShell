import os
import shutil

from shell.polut import (
    hae_polku,
    hae_nykyinen_hakemisto,
    tarkista_polku,
    aseta_nykyinen_hakemisto
)

def pwd(kayttaja):

    kotipolku = hae_polku("/", kayttaja)

    nykyinen = hae_nykyinen_hakemisto(kayttaja)

    suhteellinen = os.path.relpath(nykyinen, kotipolku)

    if suhteellinen == ".":
        print("/")
    else:
        print("/" + suhteellinen.replace(os.sep, "/"))

def cd(osat, kayttaja):
    if len(osat) < 2:
        aseta_nykyinen_hakemisto("/", kayttaja)
        return

    polku = osat[1]

    if not tarkista_polku(polku, kayttaja):
        print("Pääsy estetty.")
        return

    if not aseta_nykyinen_hakemisto(polku, kayttaja):
        print("Hakemistoa ei löydy tai polku ei ole hakemisto.")

def ls(osat, kayttaja):
    polku = "."

    yksityiskohtainen = "-l" in osat
    piilotetut = "-a" in osat

    for osa in osat[1:]:
        if not osa.startswith("-"):
            polku = osa
            break

    if not tarkista_polku(polku, kayttaja):
        print("Pääsy estetty.")
        return

    polku = hae_polku(polku, kayttaja)

    try:
        tiedostot = os.listdir(polku)

        if not piilotetut:
            tiedostot = [
                tiedosto for tiedosto in tiedostot
                if not tiedosto.startswith(".")
            ]

        tiedostot = [
            tiedosto for tiedosto in tiedostot
            if tiedosto != "__pycache__"
        ]

        for tiedosto in sorted(tiedostot):
            koko_polku = os.path.join(polku, tiedosto)

            if yksityiskohtainen:
                tiedot = os.stat(koko_polku)
                koko = tiedot.st_size

                tyyppi = "DIR " if os.path.isdir(koko_polku) else "FILE"

                print(f"{tyyppi} {koko:>10} B  {tiedosto}")
            else:
                print(tiedosto)

    except FileNotFoundError:
        print("Hakemistoa ei löydy.")
    except NotADirectoryError:
        print("Annettu polku ei ole hakemisto.")
    except PermissionError:
        print("Ei käyttöoikeutta hakemistoon.")
    except OSError as virhe:
        print(f"Virhe hakemiston lukemisessa: {virhe}")

def cd(osat, kayttaja):
    if len(osat) < 2:
        aseta_nykyinen_hakemisto("/", kayttaja)
        return

    polku = osat[1]

    if not tarkista_polku(polku, kayttaja):
        print("Pääsy estetty.")
        return

    if not aseta_nykyinen_hakemisto(polku, kayttaja):
        print("Hakemistoa ei löydy tai polku ei ole hakemisto.")

def mkdir(osat, kayttaja):
    if len(osat) < 2:
        print("Käyttö: mkdir <hakemisto>")
        return

    nimi = osat[1]

    if not tarkista_polku(nimi, kayttaja):
        print("Pääsy estetty.")
        return

    kohde = hae_polku(nimi, kayttaja)

    try:
        os.mkdir(kohde)
        print(f"Hakemisto luotu: {nimi}")
    except FileExistsError:
        print("Hakemisto tai tiedosto on jo olemassa.")
    except PermissionError:
        print("Ei käyttöoikeutta hakemiston luomiseen.")
    except OSError as virhe:
        print(f"Virhe hakemiston luomisessa: {virhe}")

def touch(osat, kayttaja):
    if len(osat) < 2:
        print("Käyttö: touch <tiedosto>")
        return

    nimi = osat[1]

    if not tarkista_polku(nimi, kayttaja):
        print("Pääsy estetty.")
        return

    kohde = hae_polku(nimi, kayttaja)

    try:
        with open(kohde, "x", encoding="utf-8"):
            pass
        print(f"Tiedosto luotu: {nimi}")
    except FileExistsError:
        print("Tiedosto on jo olemassa.")
    except PermissionError:
        print("Ei käyttöoikeutta tiedoston luomiseen.")
    except OSError as virhe:
        print(f"Virhe tiedoston luomisessa: {virhe}")

def cat(osat, kayttaja):
    if len(osat) < 2:
        print("Käyttö: cat <tiedosto>")
        return

    nimi = osat[1]

    if not tarkista_polku(nimi, kayttaja):
        print("Pääsy estetty.")
        return

    kohde = hae_polku(nimi, kayttaja)

    try:
        with open(kohde, "r", encoding="utf-8") as tiedosto:
            sisalto = tiedosto.read()
            print(sisalto)
    except FileNotFoundError:
        print("Tiedostoa ei löydy.")
    except PermissionError:
        print("Ei käyttöoikeutta tiedoston lukemiseen.")
    except IsADirectoryError:
        print("Annettu polku on hakemisto, ei tiedosto.")
    except UnicodeDecodeError:
        print("Tiedostoa ei voida lukea tekstimuodossa.")
    except OSError as virhe:
        print(f"Virhe tiedoston lukemisessa: {virhe}")

def rm(osat, kayttaja):
    if len(osat) < 2:
        print("Käyttö: rm <kohde> [-r | -d]")
        return

    rekursiivinen = "-r" in osat
    tyhja_hakemisto = "-d" in osat

    nimi = next(
        (osa for osa in osat[1:] if osa not in ["-r", "-d"]),
        None
    )

    if nimi is None:
        print("Kohdetta ei määritetty.")
        return

    if not tarkista_polku(nimi, kayttaja):
        print("Pääsy estetty.")
        return

    kohde = hae_polku(nimi, kayttaja)

    if not os.path.lexists(kohde):
        print("Kohdetta ei löydy.")
        return

    if os.path.isdir(kohde) and not os.path.islink(kohde):
        if not rekursiivinen and not tyhja_hakemisto:
            print("Hakemiston poistamiseen tarvitaan -r tai -d.")
            return

        vahvistus = input(f"Poistetaanko hakemisto '{nimi}'? (k/e): ")

        if vahvistus.lower() != "k":
            print("Poistaminen peruutettu.")
            return

        try:
            if rekursiivinen:
                shutil.rmtree(kohde)
            else:
                os.rmdir(kohde)
            print(f"Hakemisto poistettu: {nimi}")
        except OSError as virhe:
            print(f"Virhe: {virhe}")
    else:
        vahvistus = input(f"Poistetaanko tiedosto '{nimi}'? (k/e): ")

        if vahvistus.lower() != "k":
            print("Poistaminen peruutettu.")
            return

        try:
            os.remove(kohde)
            print(f"Tiedosto poistettu: {nimi}")
        except OSError as virhe:
            print(f"Virhe: {virhe}")

def mv(osat, kayttaja):
    if len(osat) < 3:
        print("Käyttö: mv <lähde> <kohde>")
        return

    lahde, kohde = osat[1], osat[2]

    if not tarkista_polku(lahde, kayttaja) or not tarkista_polku(kohde, kayttaja):
        print("Pääsy estetty.")
        return

    lahde_polku = hae_polku(lahde, kayttaja)
    kohde_polku = hae_polku(kohde, kayttaja)

    try:
        if os.path.isdir(kohde_polku):
            kohde_polku = os.path.join(
                kohde_polku, os.path.basename(lahde_polku))

        os.rename(lahde_polku, kohde_polku)
        print(f"Siirretty: {lahde} -> {kohde}")
    except FileNotFoundError:
        print("Lähdettä tai kohdehakemistoa ei löydy.")
    except PermissionError:
        print("Ei käyttöoikeutta siirtämiseen.")
    except OSError as virhe:
        print(f"Virhe siirtämisessä: {virhe}")

def cp(osat, kayttaja):
    if len(osat) < 3:
        print("Käyttö: cp <lähde> <kohde> [-r]")
        return

    rekursiivinen = "-r" in osat
    kohteet = [osa for osa in osat[1:] if osa != "-r"]

    if len(kohteet) != 2:
        print("Käyttö: cp <lähde> <kohde> [-r]")
        return

    lahde, kohde = kohteet

    if not tarkista_polku(lahde, kayttaja) or not tarkista_polku(kohde, kayttaja):
        print("Pääsy estetty.")
        return

    lahde_polku = hae_polku(lahde, kayttaja)
    kohde_polku = hae_polku(kohde, kayttaja)

    try:
        if not os.path.exists(lahde_polku):
            print("Lähdettä ei löydy.")
            return

        if os.path.isdir(lahde_polku) and not os.path.islink(lahde_polku):
            if not rekursiivinen:
                print("Hakemiston kopiointiin tarvitaan -r.")
                return

            if os.path.exists(kohde_polku):
                print("Kohde on jo olemassa.")
                return

            shutil.copytree(lahde_polku, kohde_polku)

        else:
            if os.path.isdir(kohde_polku):
                kohde_polku = os.path.join(
                    kohde_polku, os.path.basename(lahde_polku))

            if os.path.exists(kohde_polku):
                vahvistus = input(
                    f"Kohde '{kohde}' on jo olemassa. Ylikirjoitetaanko? (k/e): "
                )

                if vahvistus.lower() != "k":
                    print("Kopiointi peruutettu.")
                    return

            shutil.copy2(lahde_polku, kohde_polku)

        print(f"Kopioitu: {lahde} -> {kohde}")

    except FileNotFoundError:
        print("Lähdettä tai kohdehakemistoa ei löydy.")
    except PermissionError:
        print("Ei käyttöoikeutta kopiointiin.")
    except shutil.Error as virhe:
        print(f"Kopiointivirhe: {virhe}")
    except OSError as virhe:
        print(f"Virhe kopioinnissa: {virhe}")
