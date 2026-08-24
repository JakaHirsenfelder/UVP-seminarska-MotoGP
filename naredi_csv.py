"""
naredi_csv.py

Zapiše podatke v dve ločeni CSV datoteki:
- podatki/prvaki.csv   (leto, voznik, konstruktor)
- podatki/vozniki.csv  (ime, drzava, leto_rojstva)
"""

import os
import pandas as pd

MAPA_PODATKI = "podatki"
POT_PRVAKI_CSV = os.path.join(MAPA_PODATKI, "prvaki.csv")
POT_VOZNIKI_CSV = os.path.join(MAPA_PODATKI, "vozniki.csv")


def shrani_prvake_v_csv(prvaki):
    df = pd.DataFrame(prvaki)
    df.to_csv(POT_PRVAKI_CSV, index=False, encoding="utf-8-sig")
    print(f"Shranjenih {len(df)} prvakov v {POT_PRVAKI_CSV}")


def shrani_voznike_v_csv(vozniki):
    df = pd.DataFrame(vozniki)
    df = df.drop_duplicates(subset="ime") # Ceprav ne bi bilo treba; predlog UI
    df.to_csv(POT_VOZNIKI_CSV, index=False, encoding="utf-8-sig")
    print(f"Shranjenih {len(df)} voznikov v {POT_VOZNIKI_CSV}")


if __name__ == "__main__":
    from obdelava import izlusci_prvake, izlusci_vse_voznike

    prvaki = izlusci_prvake()
    shrani_prvake_v_csv(prvaki)

    vozniki = izlusci_vse_voznike()
    shrani_voznike_v_csv(vozniki)
