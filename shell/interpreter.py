from prompt_toolkit import prompt
from prompt_toolkit.completion import Completer, Completion, PathCompleter
from prompt_toolkit.document import Document
from shell.auth import lisaa_kayttaja, poista_kayttaja, hae_kayttajat, lue_salasana
from shell.prompt import hae_kehote
from komennot.system import clear, date, whoami, version
from komennot.editor import nano
from komennot.filesystem import (
    ls, cd, mkdir, touch, cat, rm, mv, pwd
)
from komennot.utility import help

from prompt_toolkit import prompt
from prompt_toolkit.completion import Completer, Completion, PathCompleter
from prompt_toolkit.document import Document

from shell.prompt import hae_kehote
from shell.auth import (
    lisaa_kayttaja,
    poista_kayttaja,
    hae_kayttajat,
    lue_salasana
)

from komennot.system import clear, date, whoami, version
from komennot.filesystem import (
    ls, cd, mkdir, touch, cat, rm, mv, pwd
)
from komennot.utility import help
from komennot.python import suorita_python

def lisaa_kayttaja_komento(nykyinen_kayttaja):
    if nykyinen_kayttaja != "root":
        print("Vain root voi luoda käyttäjiä!")
        return

    kayttajatunnus = input("Uusi käyttäjätunnus: ").strip()
    salasana = lue_salasana("Salasana: ")
    vahvistus = lue_salasana("Vahvista salasana: ")

    if salasana != vahvistus:
        print("Salasanat eivät täsmää!")
        return

    try:
        lisaa_kayttaja(nykyinen_kayttaja, kayttajatunnus, salasana)
        print(f"Käyttäjä '{kayttajatunnus}' luotu onnistuneesti!")
    except (ValueError, PermissionError) as virhe:
        print(f"Virhe: {virhe}")

def nayta_kayttajat():
    for kayttaja in hae_kayttajat():
        print(kayttaja)

def poista_kayttaja_komento(osat, nykyinen_kayttaja):
    if nykyinen_kayttaja != "root":
        print("Vain root voi poistaa käyttäjiä!")
        return

    if len(osat) < 2:
        print("Käyttö: userdel <käyttäjänimi>")
        return

    kayttajatunnus = osat[1]

    vahvistus = input(
        f"Haluatko varmasti poistaa käyttäjän '{kayttajatunnus}'? (k/e): "
    ).lower()

    if vahvistus != "k":
        print("Poisto peruutettu.")
        return

    try:
        poista_kayttaja(nykyinen_kayttaja, kayttajatunnus)
        print(f"Käyttäjä '{kayttajatunnus}' poistettu.")
    except (ValueError, PermissionError) as virhe:
        print(f"Virhe: {virhe}")

KOMENNOT = {
    "ls": lambda osat, kayttaja: ls(osat),
    "cd": lambda osat, kayttaja: cd(osat),
    "mkdir": lambda osat, kayttaja: mkdir(osat),
    "touch": lambda osat, kayttaja: touch(osat),
    "cat": lambda osat, kayttaja: cat(osat),
    "rm": lambda osat, kayttaja: rm(osat),
    "mv": lambda osat, kayttaja: mv(osat),
    "pwd": lambda osat, kayttaja: pwd(),
    "clear": lambda osat, kayttaja: clear(),
    "date": lambda osat, kayttaja: date(),
    "whoami": lambda osat, kayttaja: whoami(kayttaja),
    "version": lambda osat, kayttaja: version(),
    "help": lambda osat, kayttaja: help(),
    "useradd": lambda osat, kayttaja: lisaa_kayttaja_komento(kayttaja),
    "users": lambda osat, kayttaja: nayta_kayttajat(),
    "userdel": lambda osat, kayttaja: poista_kayttaja_komento(osat, kayttaja),
    "nano": lambda osat, kayttaja: nano(osat),
    "python": lambda osat, kayttaja: suorita_python(osat),
}

class PyShellCompleter(Completer):
    # prompt_toolkit vaatii Completer-luokan.
    def __init__(self):
        self.polku_taydennys = PathCompleter()

    def get_completions(self, document, complete_event):
        teksti = document.text_before_cursor

        if " " not in teksti:
            for komento in list(KOMENNOT) + ["exit"]:
                if komento.startswith(teksti):
                    yield Completion(
                        komento,
                        start_position=-len(teksti)
                    )
        else:
            argumentti = teksti.rsplit(" ", 1)[-1]

            polku_dokumentti = Document(
                text=argumentti,
                cursor_position=len(argumentti)
            )

            for taydennys in self.polku_taydennys.get_completions(
                polku_dokumentti, complete_event
            ):
                yield Completion(
                    taydennys.text,
                    start_position=taydennys.start_position
                )

TAYDENNYS = PyShellCompleter()

def komentotulkki(nykyinen_kayttaja):
    while True:
        kehote = hae_kehote(nykyinen_kayttaja)

        try:
            komento = prompt(
                kehote,
                completer=TAYDENNYS,
                complete_while_typing=False
            )
        except KeyboardInterrupt:
            print("Käytä exit-komentoa sulkeaksesi PyShellin.")
            continue
        except EOFError:
            break

        osat = komento.split()

        if not osat:
            continue

        if osat[0] == "exit":
            print("PyShell suljetaan!")
            break

        kasittelija = KOMENNOT.get(osat[0])

        if kasittelija:
            kasittelija(osat, nykyinen_kayttaja)
        else:
            print("Tuntematon komento!")
