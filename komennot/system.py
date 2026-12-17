import os
from datetime import datetime

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def date():
    nyt = datetime.now()
    print(nyt.strftime("%d.%m.%Y %H:%M:%S"))


def whoami(kayttis):
    print(kayttis)

def version():
    print("PyShell v1.0")
