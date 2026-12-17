import os
import sys
from pathlib import Path

def hae_datakansio():
    if sys.platform == "win32":
        perusta = Path(os.getenv("APPDATA", Path.home()))
        return perusta / "PyShell"

    return Path.home() / ".local" / "share" / "pyshell"

DATAKANSIO = hae_datakansio()
KOTIHAKEMISTO = DATAKANSIO / "koti"
CONFIG_KANSIO = DATAKANSIO / "config"
KAYTTAJA_TIEDOSTO = CONFIG_KANSIO / "users.json"
