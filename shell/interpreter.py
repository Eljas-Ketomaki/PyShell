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
    "ls": ls,
    "cd": cd,
    "mkdir": mkdir,
    "touch": touch,
    "cat": cat,
    "rm": rm,
    "mv": mv,
    "pwd": pwd,
    "clear": clear,
    "date": date,
    "whoami": whoami,
    "version": version,
    "help": help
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
            if osat[0] in ["cd", "mkdir", "touch", "cat", "rm", "mv", "ls"]:
                komento(osat)
            elif osat[0] == "whoami":
                komento(kayttis)
            else:
                komento()
        else:
            print("Tuntematon komento!")