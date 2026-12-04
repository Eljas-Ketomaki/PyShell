import os
import datetime


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def date():
    print(datetime.date.today())


def whoami(kayttis):
    print(kayttis)


def version():
    print("PyShell v1.0")