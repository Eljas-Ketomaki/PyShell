import os

def get_prompt(kayttis):
    kotihakemisto = os.path.expanduser("~")
    nykyinen = os.getcwd()

    if nykyinen == kotihakemisto:
        polku = "~"
    elif nykyinen.startswith(kotihakemisto + os.sep):
        polku = "~/" + os.path.basename(nykyinen)
    else:
        polku = os.path.basename(nykyinen)

    return f"{kayttis}@pyshell:{polku}$ "