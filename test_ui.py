
import urllib.request

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "http://127.0.0.1:5000" #szerver címe

@pytest.fixture
def server():
    keres = urllib.request.Request(f"{BASE_URL}/reset", method="POST") #a szerver tároló kiürítése
    urllib.request.urlopen(keres)
    return BASE_URL


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    drv = webdriver.Chrome(options=options) #beállítás a chrome szerint
    yield drv
    drv.quit() #a tesztek lefutása majd eredmény függetlenül bezárja a böngészőt


def var(driver):
    return WebDriverWait(driver, 5) #timeout ha 5mp-nél hosszabb ideig várt egy feltételre

def test_oldal_betoltese(server, driver):
    driver.get(server)

    assert driver.title == "Szám-összegző" #oldal címének ellenörzése

    input_mezo = driver.find_element(By.ID, "number-input")
    gomb = driver.find_element(By.ID, "submit-button") #változók
    osszeg = driver.find_element(By.ID, "sum")

    assert input_mezo.is_displayed()
    assert gomb.is_displayed()
    assert osszeg.is_displayed() #láthatósági vizsgálat
    var(driver).until(EC.text_to_be_present_in_element((By.ID, "sum"), "0")) #az aktuális összeg=0


def test_szam_bekuldese_frissiti_az_osszeget(server, driver):
    driver.get(server)
    input_mezo = driver.find_element(By.ID, "number-input")
    gomb = driver.find_element(By.ID, "submit-button")

    input_mezo.send_keys("5") #input mezőbe 5-öt írunk
    gomb.click()
    var(driver).until(EC.text_to_be_present_in_element((By.ID, "sum"), "5")) #ellenörizzük,hogy tényleg 5-az összeg gombnyomás után

    input_mezo.send_keys("10")
    gomb.click()
    var(driver).until(EC.text_to_be_present_in_element((By.ID, "sum"), "15")) #hasonlóan 10-et még hozzáadunk

    assert driver.find_element(By.ID, "sum").text == "15" #megjelenik-e a weboldalon is


def test_ures_bevitel_hibauzenetet_ad(server, driver):
    driver.get(server)

    driver.find_element(By.ID, "submit-button").click()

    var(driver).until(
        EC.text_to_be_present_in_element((By.ID, "message"), "Adj meg egy számot!") #gombnyomás után a következő feliratnak kell lennie
    )
    assert driver.find_element(By.ID, "sum").text == "0" #ellenörzi,hogy tényleg nem változott az érték 0-ról


def test_nullazas_gomb(server, driver):
    driver.get(server)
    driver.find_element(By.ID, "number-input").send_keys("42") #tesztként beküldünk egy számot
    driver.find_element(By.ID, "submit-button").click()
    var(driver).until(EC.text_to_be_present_in_element((By.ID, "sum"), "42")) #ellenőrizzük,hogy sikerült-e a beküldés

    driver.find_element(By.ID, "reset-button").click() #reset gomb megnyomása

    var(driver).until(EC.text_to_be_present_in_element((By.ID, "sum"), "0"))
    assert driver.find_element(By.ID, "sum").text == "0" #sikerült-e a reset