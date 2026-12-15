from shell.auth import todenna_kayttaja, alusta_root, lue_salasana
from shell.interpreter import komentotulkki

def nayta_tervetuloa():
    print("================================")
    print("            PyShell")
    print("            Versio 1.0")
    print("================================")

def kirjaudu_sisaan():
    while True:
        kayttajatunnus = input("Käyttäjätunnus: ")
        salasana = lue_salasana("Salasana: ")

        if todenna_kayttaja(kayttajatunnus, salasana):
            print(f"Tervetuloa, {kayttajatunnus}!")
            print("Kirjoita help jos tarvitset apua")
            komentotulkki(kayttajatunnus)
            break

        print("Virheellinen käyttäjätunnus tai salasana.")

if __name__ == "__main__":
    nayta_tervetuloa()
    alusta_root()
    kirjaudu_sisaan()
