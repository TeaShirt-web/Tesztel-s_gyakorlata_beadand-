
import random

import requests
from locust import HttpUser, between, events, task

CEL_DARAB = 1000                       # ennyi számot küldünk be összesen
ALAP_CIM = "http://127.0.0.1:5000"     # az alkalmazás címe


class Allapot:
    lefoglalt = 0        # ennyi küldést indítottak el eddig
    folyamatban = 0      # ennyi kérés vár még válaszra
    sikeres = 0          # ennyi szám érkezett be 201-es válasszal
    sikertelen = 0       # ennyi beküldés nem sikerült
    vart_osszeg = 0      # a sikeresen beküldött számok összege
    leallitva = False    #teszt leállítása esetén igaz
    
@events.test_start.add_listener
def futas_eleje(environment, **kwargs):
    cim = environment.host or ALAP_CIM
    requests.post(f"{cim}/reset", timeout=5)
    print(f"Terheléses teszt indul: {CEL_DARAB} szám beküldése ide: {cim}") #reseteljük a tárolót az elején


@events.test_stop.add_listener
def futas_vege(environment, **kwargs):
    cim = environment.host or ALAP_CIM
    szerver_osszeg = requests.get(f"{cim}/sum", timeout=5).json()["sum"] #lekéri a szerverről az összeget

    print("\n========== TERHELÉSES TESZT EREDMÉNYE ==========")
    print(f"Sikeresen beküldött számok: {Allapot.sikeres}")
    print(f"Sikertelen beküldések:      {Allapot.sikertelen}")
    print(f"Várt összeg:                {Allapot.vart_osszeg}")
    print(f"Szerver szerinti összeg:    {szerver_osszeg}")

    if szerver_osszeg == Allapot.vart_osszeg and Allapot.sikeres >= CEL_DARAB: #ha a szerver összege megegyezik a várttal és legalább 1000 kérés sikeres akkor jó
        print("EREDMÉNY: SIKERES – nem veszett el adat terhelés alatt.")
    else:
        print("EREDMÉNY: HIBA – az összeg vagy a darabszám nem stimmel!") #hiba esetén 1-el lép ki
        environment.process_exit_code = 1
    print("================================================\n")

class SzamKuldoFelhasznalo(HttpUser): #felhasználó szimulálás
    host = ALAP_CIM
    wait_time = between(0.01, 0.1)   #a két kérés közötti rövid szünet amely tökéletes a nagy terheléshez

    @task(10)   # a súly: ezt a feladatot 10-szer gyakrabban választja
    def szam_bekuldese(self):
        if Allapot.lefoglalt >= CEL_DARAB: #sikeres cél darab
            if Allapot.folyamatban == 0 and not Allapot.leallitva:
                Allapot.leallitva = True #leállítjuk a tesztelést, ha egyetlen kérés sem várakozik már
                self.environment.runner.quit()
            return

        Allapot.lefoglalt += 1
        Allapot.folyamatban += 1
        szam = random.randint(-1000, 1000) #random érték(negatív tesztelés is van)
        try:
            with self.client.post(
                "/numbers", json={"number": szam}, catch_response=True #elküldjük a számot és mi döntjük el a végén,hogy megfelel-e
            ) as valasz:
                if valasz.status_code == 201 and valasz.json().get("number") == szam: #siker esetén változót növelünk
                    Allapot.sikeres += 1
                    Allapot.vart_osszeg += szam
                    valasz.success() #sikeres jelzés
                else:
                    Allapot.sikertelen += 1
                    valasz.failure(f"Váratlan válasz: {valasz.status_code}") #különben sikertelen
        finally:
            Allapot.folyamatban -= 1 #mindenképpen lefut

    @task(1)
    def osszeg_lekerdezese(self):
        with self.client.get("/sum", catch_response=True) as valasz: #összeg lekérése 1-es súllyal
            if valasz.status_code == 200 and "sum" in valasz.json():
                valasz.success()
            else:
                valasz.failure(f"Váratlan válasz: {valasz.status_code}")
