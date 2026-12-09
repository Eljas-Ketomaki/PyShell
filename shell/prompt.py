import os

def hae_kehote(kayttaja):
    kotihakemisto = os.path.expanduser("~")
    nykyinen_hakemisto = os.getcwd()

    if nykyinen_hakemisto == kotihakemisto:
        polku = "~"
    elif nykyinen_hakemisto.startswith(kotihakemisto + os.sep):
        polku = "~/" + os.path.basename(nykyinen_hakemisto)
    else:
        polku = os.path.basename(nykyinen_hakemisto)

    return f"{kayttaja}@pyshell:{polku}$ "
