from shell.interpreter import komentotulkki

def terve():
    print("================================")
    print("            PyShell")
    print("            Versio 1.0")
    print("================================")

def kirjaantuminen():
    kayttis = input("Käyttäjänimi: ")
    salasana = input("Salasana: ")

    # Lisää getpass myöhemmin
    if kayttis == "root" and salasana == "root":
        print(f"Tervetuloa PyShell komentotulkkiin {kayttis}!")
        komentotulkki(kayttis)
    else:
        print("Väärä käyttäjänimi tai salasana!")

if __name__ == "__main__":
    terve()
    kirjaantuminen()
