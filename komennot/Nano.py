from prompt_toolkit.application import Application
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.layout import Layout
from prompt_toolkit.layout.containers import HSplit, Window
from prompt_toolkit.layout.controls import FormattedTextControl
from prompt_toolkit.styles import Style
from prompt_toolkit.widgets import TextArea, SearchToolbar
from prompt_toolkit.search import start_search
from shell.polut import hae_polku, tarkista_polku

def nano(osat, kayttaja):
    if len(osat) < 2:
        print("Käyttö: nano <tiedosto>")
        return

    nimi = osat[1]

    if not tarkista_polku(nimi, kayttaja):
        print("Pääsy estetty.")
        return

    kohde = hae_polku(nimi, kayttaja)

    print(f"Avataan tiedosto: {nimi}")

    try:
        with open(kohde, "r", encoding="utf-8") as tiedosto:
            sisalto = tiedosto.read()
    except FileNotFoundError:
        sisalto = ""

    alkuperainen = sisalto

    tyyli = Style.from_dict({
        "alapalkki": "reverse",
    })

    while True:
        hakupalkki = SearchToolbar()

        tekstialue = TextArea(
            text=sisalto,
            multiline=True,
            scrollbar=True,
            line_numbers=True,
            search_field=hakupalkki,
            preview_search=True,
        )

        sidokset = KeyBindings()

        @sidokset.add("c-s")
        def tallenna(event):
            event.app.exit(result=("tallenna", tekstialue.text))

        @sidokset.add("c-x")
        def poistu(event):
            event.app.exit(result=("poistu", tekstialue.text))

        @sidokset.add("c-r", eager=True)
        def hae(event):
            start_search(tekstialue.control)

        alapalkki = Window(
            content=FormattedTextControl(
                text=lambda: (
                    f" {nimi}    "
                    "^S Tallenna    ^X Lopeta    ^W Hae    "
                    + (
                        "[Muokattu]"
                        if tekstialue.text != alkuperainen
                        else "[Tallennettu]"
                    )
                )
            ),
            height=1,
            style="class:alapalkki",
        )

        asettelu = HSplit([
            tekstialue,
            hakupalkki,
            alapalkki,
        ])

        sovellus = Application(
            layout=Layout(asettelu, focused_element=tekstialue),
            key_bindings=sidokset,
            full_screen=True,
            style=tyyli,
        )

        toiminto, uusi_sisalto = sovellus.run()

        sisalto = uusi_sisalto

        if toiminto == "tallenna":
            try:
                with open(kohde, "w", encoding="utf-8") as tiedosto:
                    tiedosto.write(sisalto)
                alkuperainen = sisalto
                print(f"Tiedosto tallennettu: {nimi}")
            except OSError as e:
                print(f"Tallennusvirhe: {e}")

        elif toiminto == "poistu":
            if sisalto != alkuperainen:
                vahvistus = input(
                    "Tallentamattomia muutoksia. Poistutaanko? (k/e): "
                )
                if vahvistus.lower() != "k":
                    continue
            print("Suljetaan editori.")
            break
