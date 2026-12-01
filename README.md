<!-- A README.md tökéletes megjelenése érdekében VS Code-ban nyomja meg a Ctrl + Shift + V kombinációt (Markdown Preview)! -->
<h1>Szám-összegző REST API – tesztelési beadandó</h1>
<h2>Telepítés</h2>
<p>Előfeltételek: Python 3.10 vagy újabb, Google Chrome (a UI tesztekhez), Postman (az API tesztekhez).</p>
<p>Futtattások előtt a következő parancsot kell futtatni a csomagok telepítése érdekében: <code>python -m pip install -r requirements.txt</code></p>
<h2>Mappa felépítése</h2>
<ul>
<li>app.py</li>
<li>index.html</li>
<li>load_test.py</li>
<li>postman_collection.json</li>
<li>prompt.txt</li>
<li>README.md(jelenlegi hely)</li>
<li>requirements.txt</li>
<li>test_app.py</li>
<li>test_ui.py</li>
<li>images mappa pluszként került bele a tesztek vizualizációjához(7 kép)</li>
<li>features mappa</li>
<ul>
<li>environment.py</li>
<li>osszegzes.feature</li>
<li>steps mappa</li>
<ul>
<li>osszegzes_steps.py</li>
</ul>
</ul>
</ul>
<h2>Az alkalmazás</h2>
<table>
  <thead>
    <tr>
      <th>Metódus</th>
      <th>Végpont</th>
      <th>Leírás</th>
      <th>Válasz</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>GET</code></td>
      <td><code>/</code></td>
      <td>A webes felület (<code>index.html</code>)</td>
      <td><code>200</code></td>
    </tr>
    <tr>
      <td><code>POST</code></td>
      <td><code>/numbers</code></td>
      <td>Szám beküldése, body: <code>{"number": 5}</code></td>
      <td><code>201</code>, hibás adatra <code>400</code></td>
    </tr>
    <tr>
      <td><code>GET</code></td>
      <td><code>/sum</code></td>
      <td>Az eddig beküldött számok összege</td>
      <td><code>200</code>, <code>{"sum": 5}</code></td>
    </tr>
    <tr>
      <td><code>POST</code></td>
      <td><code>/reset</code></td>
      <td>A tárolt számok törlése</td>
      <td><code>200</code></td>
    </tr>
  </tbody>
</table>

<h2>Az alkalmazás futtatása</h2>
<p>Ha megnyitottuk a mappát a visual studio codeba, akkor a  következő elérési utat kell,hogy lássuk: ....\Kovacs_Attila_Marcell_JIECIR_tesztelesbeadando>(ahol az app.py található) különben ebbe a mappába kell cd-znünk</p>
<p>Két terminálra lesz szükségünk a tesztelés és futtatás során.Az első terminálban futtassa a következő parancsot: <code>python app.py</code>ezzel létrehozódik a szerver a <a href="http://127.0.0.1:5000">http://127.0.0.1:5000</a> címen. Siker esetén a következőt kell látnia a terminálban:</p><hr><img src="./images/image.png">
<p>Kilépés Ctrl+c billentyűkombinációval</p>
<p><b>MINDEN MÁS PARANCSOT A MÁSODIK TERMINÁLBAN KELL ÍRNI!</b></p>
<h2>Tesztek futtatása</h2>
<h3>1. Unit tesztek (TDD) – nem kell hozzá futó alkalmazás</h3>
<p>A tesztek az implementáció előtt készültek (test-first).</p>
<p>A 17 teszteset lefedi a NumberStore működését (üres tároló, összeadás negatív számmal, reset, hibás típusok elutasítása), valamint az API végpontokat (státuszkódok, összeg, 5 féle hibás kérés, reset).</p>
<code>python -m pytest test_app.py -v</code>
<p>Sikeres futtatás után a következőt kell látnia:<img src="./images/image2.PNG"></p>
<h3>2. BDD tesztek – nem kell hozzá futó alkalmazás</h3>
<p>Given / When / Then forgatókönyvek a features/osszegzes.feature fájlban. A hozzá tartozó implementációja pedig a osszegzes_steps.py fájlban található meg</p>
<p>A következő parancs után: <code>python -m behave</code> a következő eredmény fog megjelenni:</p>
<img src="./images/image3.PNG">
<h2>3. API tesztek (Postman) – futó alkalmazás kell</h2>
<ol>
<li>Postmanben: Import, majd a <code>postman_collection.json</code> kiválasztása.</li>
<li>A collection melletti ⋯, majd Run.</li>
<li>A kéréseket a megadott sorrendben kell futtatni, mert egymásra épülnek (az első kérés kiüríti a tárolót), ezt tudomásul véve nyomja meg a start run gombot.</li></ol>
<p>FONTOS a szervernek futnia kell hozzá!</p>
<p>Eredménye:</p>
<img src="./images/image4.PNG">
<h3>4. UI tesztek (Selenium) – futó alkalmazás kell</h3>
<table>
  <thead>
    <tr>
      <th>Teszt</th>
      <th>Mit ellenőriz</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>test_oldal_betoltese</code></td>
      <td>Betölt az oldal, látszik a beviteli mező, a gomb és az összeg (<code>0</code>).</td>
    </tr>
    <tr>
      <td><code>test_szam_bekuldese_frissiti_az_osszeget</code></td>
      <td><code>5</code>, majd <code>10</code> beküldése után az összeg <code>5</code>, majd <code>15</code>.</td>
    </tr>
    <tr>
      <td><code>test_ures_bevitel_hibauzenetet_ad</code></td>
      <td>Üres beküldésre hibaüzenet jelenik meg, az összeg <code>0</code> marad.</td>
    </tr>
    <tr>
      <td><code>test_nullazas_gomb</code></td>
      <td>A <strong>Nullázás</strong> gomb <code>0</code>-ra állítja az összeget.</td>
    </tr>
  </tbody>
</table>
<p>A tesztek valódi Chrome böngészőt nyitnak. Minden teszt előtt kiürítik a tárolót, így egymástól függetlenek. A futtatáshoz szükséges parancs: <code>python -m pytest test_ui.py -v</code></p>
<p>FONTOS a szervernek futnia kell hozzá!</p>
<p>A végén az alábbi eredmény látható:<img src="./images/image5.PNG"></p>
<h3>5. Terheléses teszt (Locust) – futó alkalmazás kell</h3>
<p>1000 véletlen egész számot küld be 50 párhuzamos virtuális felhasználóval, majd ellenőrzi, hogy a szerver összege megegyezik-e a sikeresen beküldött számok összegével.</p>
<p>FONTOS a szervernek futnia kell hozzá!</p>
<p>Grafikus felülettel: <code>python -m locust -f load_test.py</code>, majd böngészőben <code>http://localhost:8089</code>, vagy enter megnyomása és automatikusan eljuttat a felülethez.</p>
<p>A felületen adjunk meg 50-et a felhasználónak és 10-et az indítási ütem mezőbe</p>
<img src="./images/image6.PNG">
<p>Siker esetén ezt fogjuk látni: </p>
<img src="./images/image7.PNG">
<table>
  <thead>
    <tr>
      <th>Mérőszám</th>
      <th>Érték</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Összes kérés</td>
      <td>1106</td>
    </tr>
    <tr>
      <td>Hibás kérések</td>
      <td>0</td>
    </tr>
    <tr>
      <td>Átlagos válaszidő</td>
      <td>153,65 ms</td>
    </tr>
    <tr>
      <td>Leggyorsabb válasz</td>
      <td>4 ms</td>
    </tr>
    <tr>
      <td>Leglassabb válasz</td>
      <td>734 ms</td>
    </tr>
    <tr>
      <td>Kérés/másodperc</td>
      <td>168,8</td>
    </tr>
    <tr>
      <td>Összeg-ellenőrzés</td>
      <td>SIKERES – a szerver összege megegyezett a várt összeggel</td>
    </tr>
  </tbody>
</table>
