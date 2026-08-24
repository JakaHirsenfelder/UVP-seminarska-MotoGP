# Analiza prvakov MotoGP/500cc skozi zgodovino

Projektna naloga v sklopu predmeta Uvod v programiranje analizira zgodovino svetovnih
prvakov v MotoGP/500cc. Program zajame podatke o vseh prvakih od leta 1949 do danes z
Wikipedije, jih poveže s podatki o vozniku (država, starost ob naslovu, konstruktor),
ter analizira, kako se je prvenstvo spreminjalo skozi čas.

## Elementi seminarske naloge

- `zajem_wiki.py` - Zbere vse spletne strani in jih shrani lokalno v mapo podatki
- `obdelava.py` - Obdela podatke in pomembne vzame iz html datotek
- `naredi_csv.py` - Iz podatkov ustvari 2 csv datoteki in jih lokalno shrani
- `main.py` - Poveže vse skupaj, kot nek glavni(main) program
- `analiza.ipynb` - Predstavi podatke v Jupytru za pregledno analizo
- `podatki` - To je mapa s shranjenimi html stranmi in csv datotekami
- `uporaba_ui.md` - Zapis uporabe ui med pisanjem seminarske naloge



## Namestitev, zagon in pregled grafov
# Namestitev pythona in knjižnic

1. **Ustvarite in aktivirajte virtualno okolje:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
   (na macOS/Linux: `source venv/bin/activate`)
   To je potrebno kopirati v cmd, do katerega lahko dostopate preko lupe na windovsih.

2. **Namestite potrebne knjižnice:**
   ```bash
   pip install requests beautifulsoup4 pandas matplotlib jupyter
   ```
   Te knjižnice potrebujete za delovanje programa ter da boste lahko na koncu
   pogledali grafe v Jupytru

# Prenos datotek na računalnik
Na tej spletni strani boste na vrhu videli napis "<> CODE" v zelenem pravokotniu.
Prenesite ZIP in ekstrahirajte datoteke na vaš računalnik.

# Zagon programa
Celoten program poženete preprosto z ukazom:
```python main.py```
Prilepite ga v cmd konzolo.

Program ne prenaša znova in znova vseh html datotek, te se sproti shranjujejo v mapi
podatki. Če pa bi želeli znova prenesti vse html datoteke in ponovno ustvariti csv
datoteki pa preprosto izbrišite to mapo ter ponovno poženite `main.py`, mapa se bo sama
ustvarila, datoteke pa same prenesle.

# Pregled grafou in analize
Ko program zaključi je možen pregled analize skozi datoteko `analiza.ipynb` tako, da
jo odprete (najbolje v VS Code) in na vrhu poženete `Run All`.