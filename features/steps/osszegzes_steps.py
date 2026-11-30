"""Lépésdefiníciók az osszegzes.feature fájlhoz (behave)."""

from behave import given, when, then


@given("az alkalmazás fut és még nincs beküldött szám") #adott állapot, resetelve van , összeg:0
def step_ures_alkalmazas(context):
    context.client.post("/reset")


@when("beküldöm a {szam:d} számot") #amikor beküldi a számot
def step_szam_bekuldese(context, szam):
    context.response = context.client.post("/numbers", json={"number": szam})
    assert context.response.status_code == 201, context.response.get_json() #ellenörzés


@when('beküldöm a következő számokat: "{szamok}"') #amikor beküldi a következő szám sorozatokat
def step_szamok_bekuldese(context, szamok):
    for resz in szamok.split(","):
        context.response = context.client.post(
            "/numbers", json={"number": int(resz.strip())} #darabolás és szóköz vizsgálat, a tiszta adatok miatt
        )
        assert context.response.status_code == 201


@when('beküldöm a "{szoveg}" szöveget számként') #és amikor hibás értéket küld be
def step_szoveg_bekuldese(context, szoveg):
    context.response = context.client.post("/numbers", json={"number": szoveg})


@when("lekérdezem az összeget")
def step_osszeg_lekerdezese(context):
    context.response = context.client.get("/sum") #és amikor lekéri az összeget


@then("a válasz státuszkódja {kod:d}") #akkor az elvárt kód, megegyezik az aktuális kóddal el
def step_statuszkod(context, kod):
    assert context.response.status_code == kod, (
        f"Várt: {kod}, kapott: {context.response.status_code}"
    )


@then("az összeg {osszeg:d}") #és az összeg megegyezik az elvárt összeggel
def step_osszeg(context, osszeg):
    adat = context.response.get_json()
    assert adat == {"sum": osszeg}, f"Várt összeg: {osszeg}, kapott: {adat}"
