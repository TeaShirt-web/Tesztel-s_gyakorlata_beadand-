import os
from flask import Flask, jsonify, request,send_from_directory

BASE_DIR = os.path.dirname(os.path.abspath(__file__)) #UI teszteléshez, az index.html mappájához

class NumberStore: #számok tárolására alkalmas osztály

    def __init__(self): #konstruktor
        self._numbers = []
    def reset(self):
        self._numbers.clear() #tároló kiürítése
    def add(self, number): #tárolóhoz hozzáadás,típus ellenörzéssel
        if (not isinstance(number, int) or isinstance (number,bool)):
            raise TypeError("Csak egesz szam adhato meg")
        else:
            self._numbers.append(number)
    def total(self):
        return sum(self._numbers) #tároló szummázás

def create_app(): #végpontok ellenörzése
    app=Flask(__name__)
    store=NumberStore()

    @app.get("/")
    def index():
        return send_from_directory(BASE_DIR, "index.html") #UI teszteléshez visszaadjuk az app.py mappájában lévő html-t
    
    @app.post("/numbers")
    def add_number():
         data = request.get_json(silent=True)
         if not isinstance(data, dict) or "number" not in data:
             return jsonify({"error": "Hiányzó 'number' mező."}), 400 #ha nem megfelelő az adat, nem visszük végbe a műveletet
         try:
             store.add(data["number"]) #különben hozzáadjuk
         except TypeError as exc:
            return jsonify({"error": str(exc)}), 400
         return jsonify({"number": data["number"]}), 201
    
    @app.get("/sum")
    def get_sum():
        return jsonify({"sum": store.total()}), 200 #visszaadjuk a szummázott eredményt
    
    @app.post("/reset")
    def reset():
        store.reset()
        return jsonify({"message": "A tároló kiürítve."}), 200 #tároló kiürítése, státuszkóddal jelezzük,hogy sikerült
    return app

    
if __name__ == "__main__":
    create_app().run(debug=True)
