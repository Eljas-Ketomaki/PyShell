from shell.auth import authenticate, setup_root, read_password
from shell.interpreter import komentotulkki

def terve():
    print("================================")
    print("            PyShell")
    print("            Versio 1.0")
    print("================================")

def kirjaantuminen():
    while True:
        kayttis = input("Käyttäjätunnus: ")
        salasana = read_password("Salasana: ")

        if authenticate(kayttis, salasana):
            print(f"Tervetuloa, {kayttis}!")
            komentotulkki(kayttis)
            break

        print("Virheellinen käyttäjätunnus tai salasana.")

if __name__ == "__main__":
    terve()
    setup_root()
    kirjaantuminen()
    