"""
obdelava.py

Naloga tega modula: iz shranjenih HTML datotek obdela podatke
(z BeautifulSoup) v obliko seznamov slovarjev, pripravljeno za CSV.
"""

import os
import re
from bs4 import BeautifulSoup

MAPA_PODATKI = "podatki"
MAPA_PRVAKI_HTML = os.path.join(MAPA_PODATKI, "html_prvaki")
MAPA_VOZNIKI_HTML = os.path.join(MAPA_PODATKI, "html_vozniki")


def izlusci_prvake():
    """ Prebere podatki/html_prvaki/prvaki.html in pripravi tabelo prvakov."""

    pot = "podatki/html_prvaki/prvaki.html"
    with open(pot, encoding="utf-8") as f:
        soup = BeautifulSoup(f, "html.parser")

    vse_tabele = soup.find_all("table", class_="wikitable")
    if not vse_tabele:
        raise ValueError("Na strani ni bilo mogoče najti nobene tabele 'wikitable'.")


    vzorec = re.compile(r"^\s*(.*?)\s*\(([^)]*)\)\s*$")
    prvaki = []

    # ZUNANJA ZANKA; čez vseh 13 tabel, ker ni 1 velike tabele
    for tabela in vse_tabele:   
        vrstice = tabela.find_all("tr")

        # 1. korak: poisci, kateri stolpec je 500cc/MotoGP
        stolpec_motogp = None
        for vrstica in vrstice[:3]:
            glave = vrstica.find_all("th")
            for i, glava in enumerate(glave):
                besedilo = glava.get_text(strip=True).lower()
                if "500" in besedilo or "motogp" in besedilo:
                    stolpec_motogp = i
                    break
            if stolpec_motogp is not None:
                break

        if stolpec_motogp is None:
            # Privzeto: leto je stolpec 0, 500cc/MotoGP je stolpec 1
            stolpec_motogp = 1

        # 2. korak: regex za locevanje "Ime Priimek (Konstruktor)"
        
        
        for vrstica in vrstice:
            celice = vrstica.find_all(["td", "th"])
            if len(celice) <= stolpec_motogp:
                continue  # premalo stolpcev, verjetno vrstica z naslovi

            # Leto je obicajno v prvem stolpcu vrstice
            leto_besedilo = celice[0].get_text(strip=True)
            ujemanje_leta = re.search(r"\d{4}", leto_besedilo)
            if not ujemanje_leta:
                continue  # ni podatkovna vrstica (npr. glava tabele)
            leto = int(ujemanje_leta.group())

            vsebina = celice[stolpec_motogp].get_text(" ", strip=True)
            if not vsebina or vsebina in ("—", "-", "–"):
                continue  # ta razred v tem letu ni bil podeljen ali prazna celica

            ujemanje = vzorec.match(vsebina)
            if ujemanje:
                voznik = ujemanje.group(1).strip()
                konstruktor = ujemanje.group(2).strip()
            else:
                # Ni oklepajev; vzamemo celotno besedilo kot ime voznika
                voznik = vsebina.strip()
                konstruktor = ""

            prvaki.append({
                "leto": leto,
                "voznik": voznik,
                "konstruktor": konstruktor,
            })

    return prvaki


PRESLIKAVA_DRZAV = {
    "Kingdom of Italy": "Italy",
    "Province of Macerata": "Italy"
} # To uporabim v naslednji fun v 4.koraku


def izlusci_voznika(pot_do_datoteke, izvirno_ime):
    """ Prebere eno HTML stran voznika in pobere državo ter datum rojstva
    iz infoboxa (tabela na desni strani Wikipedia članka, class="infobox").
    Vrne:
        slovar, npr. {"ime": "Marc Márquez", "drzava": "Spain", "leto_rojstva": 1993}
        ali None, če podatkov ni bilo mogoče najti (npr. stran ne obstaja)
    """

    try:
        with open(pot_do_datoteke, encoding="utf-8") as f:
            soup = BeautifulSoup(f, "html.parser")
    except (FileNotFoundError, OSError):
        return None

    infobox = soup.find("table", class_="infobox")
    if infobox is None:
        return None

    # 1. korak: ime voznika

    # To sedaj dobim z argumentom izvirno_ime, saj wiki "heca" 
    # (uskakovali so nazivi MBE,OBE,AM..) in nekateri so imeli cela imena Nicky -> Nicholas


    # 2. korak: poišči vrstice "Born" in "Nationality"
    besedilo_born = None
    besedilo_nationality = None
    for vrstica in infobox.find_all("tr"):
        glava = vrstica.find("th")
        if not glava:
            continue
        naslov = glava.get_text(strip=True).lower()
        celica = vrstica.find("td")
        if celica is None:
            continue
        if "born" in naslov:
            besedilo_born = celica.get_text(" ", strip=True)
        elif "nationality" in naslov:
            besedilo_nationality = celica.get_text(" ", strip=True)

    if besedilo_born is None and besedilo_nationality is None:
        return None

    # 3. korak: leto rojstva (samo iz "Born")
    leto_rojstva = None
    if besedilo_born:
        ujemanje_leta = re.search(r"\b(1[89]\d{2}|20\d{2})\b", besedilo_born)
        if ujemanje_leta:
            leto_rojstva = int(ujemanje_leta.group())

    # 4. korak: država
    drzava = None
    if besedilo_born:
        ocisceno = re.sub(r"\(age\s*\d+\)", "", besedilo_born, flags=re.IGNORECASE).strip()
        if "," in ocisceno:
            drzava = re.sub(r"\[.*?\]", "", ocisceno.split(",")[-1]).strip()
        elif leto_rojstva:
            ujemanje_leta_v_ocisecenem = re.search(r"\b(1[89]\d{2}|20\d{2})\b", ocisceno)
            za_letnico = ocisceno[ujemanje_leta_v_ocisecenem.end():].strip()
            drzava = za_letnico if za_letnico else None

    # Rezerva: če iz "Born" ni bilo mogoče dobiti kraja, vzemi "Nationality"
    # (opozorilo: to je pridevnik, npr. "Italian", ne ime države "Italy")
    ## if not drzava and besedilo_nationality:
    ##     drzava = besedilo_nationality

    if not drzava:
        return None

    drzava = PRESLIKAVA_DRZAV.get(drzava, drzava)

    return {
        "ime": izvirno_ime,
        "drzava": drzava,
        "leto_rojstva": leto_rojstva,
    }



def izlusci_vse_voznike(imena_voznikov):
    """
    Sprehodi se čez vse datoteke v MAPA_VOZNIKI_HTML, na vsako pokliče
    izlusci_voznika, in zbere rezultate v seznam."""

    vozniki = []
    for ime in imena_voznikov:
        ime_datoteke = ime.lower().replace(" ", "_") + ".html"
        pot_do_datoteke = os.path.join(MAPA_VOZNIKI_HTML, ime_datoteke)
        podatki = izlusci_voznika(pot_do_datoteke, ime)
        if podatki is not None:
            vozniki.append(podatki)

    return vozniki



if __name__ == "__main__":
    prvaki = izlusci_prvake()
    print(f"Izluščenih prvakov: {len(prvaki) if prvaki else 0}")