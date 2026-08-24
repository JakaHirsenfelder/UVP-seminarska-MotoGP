"""
zajem_wiki.py

Naloga tega modula: prenesti HTML strani s spleta in jih shraniti lokalno,
da jih kasneje lahko uporabim brez ponovnega klicanja spleta.

VIRA:
1. Stran s tabelo vseh prvakov po letih:
   https://en.wikipedia.org/wiki/List_of_Grand_Prix_motorcycle_racing_World_Riders%27_Champions_by_year

2. Posamezne strani voznikov (ena stran na vsakega unikatnega prvaka):
   https://en.wikipedia.org/wiki/Ime_Priimek
"""

import os
import time
import requests

MAPA_PODATKI = "podatki"
MAPA_PRVAKI_HTML = os.path.join(MAPA_PODATKI, "html_prvaki")
MAPA_VOZNIKI_HTML = os.path.join(MAPA_PODATKI, "html_vozniki")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
SEJA = requests.Session()       # To sem uporabi, ker je request.get sprozil prevec napak 403 pri prenosu html
SEJA.headers.update(HEADERS)

URL_PRVAKI = "https://en.wikipedia.org/wiki/List_of_Grand_Prix_motorcycle_racing_World_Riders%27_Champions_by_year"
URL_VOZNIK_OSNOVA = "https://en.wikipedia.org/wiki/"


def prenesi_stran_prvakov():
    """ Prenese eno samo stran s tabelo vseh prvakov po letih in jo shrani
    v podatki/html_prvaki/prvaki.html.
    """

    # 1. korak: ustvari mapo, ce se ne obstaja
    os.makedirs(MAPA_PRVAKI_HTML, exist_ok=True)
    pot_do_datoteke = os.path.join(MAPA_PRVAKI_HTML, "prvaki.html")

    # 2. korak: ce je datoteka ze prenesena, ne prenasaj znova
    if os.path.exists(pot_do_datoteke):
        print(f"Datoteka že obstaja, preskakujem: {pot_do_datoteke}")
        return

    # 3. korak: prenesi stran
    odziv = SEJA.get(URL_PRVAKI)
    if odziv.status_code != 200: # koda 200 pomeni da je vse vredu
        print(f"Napaka pri prenosu ({odziv.status_code}): {URL_PRVAKI}")
        return

    # 4. korak: shrani vsebino v datoteko
    with open(pot_do_datoteke, "w", encoding="utf-8") as f:
        f.write(odziv.text)

    print(f"Stran shranjena: {pot_do_datoteke}")



def prenesi_strani_voznikov(imena_voznikov):
    """ Za vsako ime v seznamu 'imena_voznikov' prenese Wikipedia stran tega
    voznika in jo shrani v podatki/html_vozniki/"ime".html.
    """
    # 1. korak: ustvari mapo, ce se ne obstaja
    os.makedirs(MAPA_VOZNIKI_HTML, exist_ok=True)

    # 2. korak: sestavi varno ime datoteke
    for ime in imena_voznikov:
        ime_datoteke = ime.lower().replace(" ", "_") + ".html"
        pot_do_datoteke = os.path.join(MAPA_VOZNIKI_HTML, ime_datoteke)

        # 3. korak: ce je stran ze prenesena, preskoci; npr. Rossi, Marquez
        if os.path.exists(pot_do_datoteke):
            print(f"Datoteka že obstaja, preskakujem: {ime}")
            continue

        # 4. korak: sestavi URL in prenesi stran
        url = URL_VOZNIK_OSNOVA + ime.replace(" ", "_")

        MAKS_POSKUSOV = 2
        for poskus in range(MAKS_POSKUSOV):
            odziv = SEJA.get(url)
            if odziv.status_code == 200:
                break # uspeh
            print(f"Poskus {poskus + 1}/{MAKS_POSKUSOV} neuspešen ({odziv.status_code}) za {ime}")
            if poskus < MAKS_POSKUSOV - 1:
                time.sleep(8)   # počakaj dlje pred ponovnim poskusom

        if odziv.status_code != 200:
            print(f"Dokončna napaka za {ime} po {MAKS_POSKUSOV} poskusih")
            continue

        # 5. korak: shrani vsebino v datoteko
        with open(pot_do_datoteke, "w", encoding="utf-8") as f:
            f.write(odziv.text)

        print(f"Stran shranjena: {ime}")

        # 6. korak: premor med zahtevami (samo, ko smo dejansko poslali zahtevo)
        time.sleep(2.0)


if __name__ == "__main__":
    prenesi_stran_prvakov()