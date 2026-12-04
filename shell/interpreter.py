from prompt_toolkit import prompt
from prompt_toolkit.completion import Completer, Completion, PathCompleter
from prompt_toolkit.document import Document

from shell.prompt import get_prompt
from komennot.system import clear, date, whoami, version
from komennot.filesystem import (
    ls, cd, mkdir, touch, cat, rm, mv, pwd
)
from komennot.utility import help


KOMENNOT = {
    "ls": lambda osat, kayttis: ls(osat),
    "cd": lambda osat, kayttis: cd(osat),
    "mkdir": lambda osat, kayttis: mkdir(osat),
    "touch": lambda osat, kayttis: touch(osat),
    "cat": lambda osat, kayttis: cat(osat),
    "rm": lambda osat, kayttis: rm(osat),
    "mv": lambda osat, kayttis: mv(osat),
    "pwd": lambda osat, kayttis: pwd(),
    "clear": lambda osat, kayttis: clear(),
    "date": lambda osat, kayttis: date(),
    "whoami": lambda osat, kayttis: whoami(kayttis),
    "version": lambda osat, kayttis: version(),
    "help": lambda osat, kayttis: help()
}


class PyShellCompleter(Completer): # Pakko käyttää luokkaa :D
    def __init__(self):
        self.path_completer = PathCompleter()

    def get_completions(self, document, complete_event):
        text = document.text_before_cursor

        if " " not in text:
            for komento in list(KOMENNOT) + ["exit"]:
                if komento.startswith(text):
                    yield Completion(
                        komento,
                        start_position=-len(text)
                    )
        else:
            argumentti = text.rsplit(" ", 1)[-1]

            path_document = Document(
                text=argumentti,
                cursor_position=len(argumentti)
            )

            for completion in self.path_completer.get_completions(
                path_document, complete_event
            ):
                yield Completion(
                    completion.text,
                    start_position=completion.start_position
                )


TAYDENNYS = PyShellCompleter()


def komentotulkki(kayttis):
    while True:
        kehote = get_prompt(kayttis)

        try:
            komento = prompt(
                kehote,
                completer=TAYDENNYS,
                complete_while_typing=False
            )
        except KeyboardInterrupt:
            print(f"Käytä exit-komentoa sulkeaksesi PyShellin.")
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
            kasittelija(osat, kayttis)
        else:
            print("Tuntematon komento!")
