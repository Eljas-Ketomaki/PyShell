import os
import sys

from prompt_toolkit import prompt
from prompt_toolkit.completion import PathCompleter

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

def komentotulkki(kayttis):
    while True:
        kehote = get_prompt(kayttis)

        if sys.stdin.isatty():
            komento = prompt(
                kehote,
                completer=PathCompleter()
            )
        else:
            komento = input(kehote)

        osat = komento.split()

        if not osat:
            continue

        if osat[0] == "exit":
            print("PyShell suljetaan!")
            break

        komento = KOMENNOT.get(osat[0])

        if komento:
            komento(osat, kayttis)
        else:
            print("Tuntematon komento!")