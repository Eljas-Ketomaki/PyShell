import os

def pwd():
    print(os.getcwd())

def ls(osat):
    polku = "."
    yksityiskohtainen = "-l" in osat
    piilotetut = "-a" in osat

    for osa in osat[1:]:
        if not osa.startswith("-"):
            polku = osa
            break

    try:
        tiedostot = os.listdir(polku)

        if not piilotetut:
            tiedostot = [
                tiedosto for tiedosto in tiedostot
                if not tiedosto.startswith(".")
            ]

        for tiedosto in sorted(tiedostot):
            koko_polku = os.path.join(polku, tiedosto)

            if yksityiskohtainen:
                tiedot = os.stat(koko_polku)
                koko = tiedot.st_size

                if os.path.isdir(koko_polku):
                    tyyppi = "DIR "
                else:
                    tyyppi = "FILE"

                print(f"{tyyppi} {koko:>10} B  {tiedosto}")

            else:
                print(tiedosto)

    except FileNotFoundError:
        print("Hakemistoa ei löydy.")

    except NotADirectoryError:
        print("Annettu polku ei ole hakemisto.")

    except PermissionError:
        print("Ei käyttöoikeutta hakemistoon.")

    except OSError as e:
        print(f"Virhe hakemiston lukemisessa: {e}")

def cd(osat):
    if len(osat) < 2:
        print("Käyttö: cd <hakemisto>")
        return

    polku = osat[1]

    try:
        os.chdir(polku)

    except FileNotFoundError:
        print("Hakemistoa ei löydy.")

    except NotADirectoryError:
        print("Polku ei ole hakemisto.")

    except PermissionError:
        print("Ei käyttöoikeutta hakemistoon.")

def mkdir(osat):
    if len(osat) < 2:
        print("Käyttö: mkdir <hakemisto>")
        return

    nimi = osat[1]

    try:
        os.mkdir(nimi)
        print(f"Hakemisto luotu: {nimi}")

    except FileExistsError:
        print("Hakemisto tai tiedosto on jo olemassa.")

    except PermissionError:
        print("Ei käyttöoikeutta hakemiston luomiseen.")

    except OSError as e:
        print(f"Virhe hakemiston luomisessa: {e}")

def touch(osat):
    if len(osat) < 2:
        print("Käyttö: touch <tiedosto>")
        return

    nimi = osat[1]

    try:
        with open(nimi, "x") as tiedosto:
            pass

        print(f"Tiedosto luotu: {nimi}")

    except FileExistsError:
        print("Tiedosto on jo olemassa.")

    except PermissionError:
        print("Ei käyttöoikeutta tiedoston luomiseen.")

    except OSError as e:
        print(f"Virhe tiedoston luomisessa: {e}")

def cat(osat):
    if len(osat) < 2:
        print("Käyttö: cat <tiedosto>")
        return

    nimi = osat[1]

    try:
        with open(nimi, "r", encoding="utf-8") as tiedosto:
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

    except OSError as e:
        print(f"Virhe tiedoston lukemisessa: {e}")

def rm(osat): # Huuhu, pitkä fuktio :D
    if len(osat) < 2:
        print("Käyttö: rm <kohde> [-r | -d]")
        return

    rekursiivinen = "-r" in osat
    tyhja_hakemisto = "-d" in osat

    nimi = None

    for osa in osat[1:]:
        if osa not in ["-r", "-d"]:
            nimi = osa
            break

    if nimi is None:
        print("Kohdetta ei määritetty.")
        return

    if not os.path.exists(nimi):
        print("Kohdetta ei löydy.")
        return

    if os.path.isdir(nimi):
        if not rekursiivinen and not tyhja_hakemisto:
            print("Hakemiston poistamiseen tarvitaan -r tai -d.")
            return

        vahvistus = input(f"Poistetaanko hakemisto '{nimi}'? (k/e): ")

        if vahvistus.lower() != "k":
            print("Poistaminen peruutettu.")
            return

        try:
            if rekursiivinen:
                import shutil
                shutil.rmtree(nimi)
            else:
                os.rmdir(nimi)

            print(f"Hakemisto poistettu: {nimi}")

        except OSError as e:
            print(f"Virhe: {e}")

    else:
        vahvistus = input(f"Poistetaanko tiedosto '{nimi}'? (k/e): ")

        if vahvistus.lower() != "k":
            print("Poistaminen peruutettu.")
            return

        try:
            os.remove(nimi)
            print(f"Tiedosto poistettu: {nimi}")

        except OSError as e:
            print(f"Virhe: {e}")

def mv(osat):
    if len(osat) < 3:
        print("Käyttö: mv <lähde> <kohde>")
        return

    lahde = osat[1]
    kohde = osat[2]

    try:
        if os.path.isdir(kohde):
            kohde = os.path.join(kohde, os.path.basename(lahde))

        os.rename(lahde, kohde)
        print(f"Siirretty: {lahde} -> {kohde}")

    except FileNotFoundError:
        print("Lähdettä tai kohdehakemistoa ei löydy.")

    except PermissionError:
        print("Ei käyttöoikeutta siirtämiseen.")

    except OSError as e:
        print(f"Virhe siirtämisessä: {e}")
