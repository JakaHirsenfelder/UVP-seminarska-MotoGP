"""main.py
Glavna skripta:
1. zajem HTML strani (prvaki + posamezni vozniki)
2. obdelava podatkov
3. shranjevanje v CSV 
"""


from zajem_wiki import prenesi_stran_prvakov, prenesi_strani_voznikov
from obdelava import izlusci_prvake, izlusci_vse_voznike
from naredi_csv import shrani_prvake_v_csv, shrani_voznike_v_csv

def main_funkcija():
   print("==PROGRAM SE JE ZAČEL==")

   prenesi_stran_prvakov()

   prvaki = izlusci_prvake()
   print(f"Vseh prvakov: {len(prvaki)}")

   unikatna_imena = list({p["voznik"] for p in prvaki})
   print(f"Unikatnih voznikov: {len(unikatna_imena)}")

   prenesi_strani_voznikov(unikatna_imena)

   vozniki = izlusci_vse_voznike(unikatna_imena)
   print(f"Uspešno prenesenih voznikov: {len(vozniki)}/{len(unikatna_imena)}")
   # for v in vozniki:
   #    print(v)

   shrani_prvake_v_csv(prvaki)
   shrani_voznike_v_csv(vozniki)

   print("Analizo prvakov si lahko ogledate v datoteki `analzia.ipynb`")
   print("==PROGRAM `main.py` JE ZAKLJUČIL==")

   
if __name__ == "__main__":
   main_funkcija()