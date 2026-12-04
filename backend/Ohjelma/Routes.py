from flask import Flask, jsonify, request
from flask_cors import CORS
from database import mysql_connection
from calculation import distance_between_airpots, calculate_battery_usage, can_fly, calculate_points
from SQL_haut import SQLhaut

connection = mysql_connection() 
connection.autocommit = True 

app = Flask(__name__)
CORS(app)
#aloitus
@app.route('/Start/<name>')
def start(name):
    start = SQLhaut.random_airport()[0]
    start_airport = start["ident"]
    tulos = SQLhaut.player(name, start_airport, 100, 0)
    return jsonify({"Pelaaja luotu": tulos})

#Stats
@app.route('/Stats/<n>')
def Staats(n):
    haku = SQLhaut.stats(n)
    return jsonify(haku)

#Leaderboard
@app.route('/Leaderboard/')
def leaderboard():
    haku = SQLhaut.get_all_score()
    return jsonify(haku)


#tää arppo 6 lentokenttää mihin voit mennä tän hetkisestä paikasta ja
#se laskee matkat jokaiseen kohteesen ja 
#tää laskee paljonko pisteittä sat josmeet tiettyy kohteesenn 
#tää palauttaa onko kohde small_airport,medium_airport tai Large_airport
@app.route('/options/<name>/')
def options(name):
    kohteet = SQLhaut.random_airport(6)
    tiedot = SQLhaut.stats(name)
    buff_sahko = tiedot[0]["Buff_sahko"]
    nykyinen = SQLhaut.current_airport(name)  # palauttaa lat and long
    if nykyinen is None:
        return jsonify({"error": "Kenttää tai pelaajaa ei löytynyt"})
    tulokset = []
    for kohde in kohteet:
        cord = (kohde["latitude_deg"], kohde["longitude_deg"])
        distance = distance_between_airpots(nykyinen, cord)
        tulokset.append({
            "kohde": kohde,
            "akku_kulu": calculate_battery_usage(distance, buff_sahko),
            "pisteet": calculate_points(distance),
            "Buff_sahko": buff_sahko,
            "distance": distance,
        })
    return jsonify(tulokset)

#sävoit lähettää tietoo tänne näin esim:
#fetch("http://127.0.0.1:3000/fly", {
#method: "POST",
#headers: { "Content-Type": "application/json" },
#body: JSON.stringify({ name: "Test", ident: "NZQN", akku_kulu: 10, pisteet: 500, lat: 60.3, lon: 24.9 })
#})
@app.route('/fly', methods=['POST'])
def fly():
    data = request.get_json()
    print(data)
    name = data['name']
    akku_kulu = data['akku_kulu']

    battery = SQLhaut.get_battery(name)
    if battery is None:
        return jsonify({"error": "pelaajaa ei löydy"})

    if not can_fly(battery['battery'], akku_kulu):
        return jsonify({"game_over": True, "message": "Akku loppui"})

    SQLhaut.update_player({"ident": data['ident']}, name, akku_kulu, data['pisteet'])

    voitto = SQLhaut.get_score(name) >= 100
    return jsonify({"game_over": False, "won": voitto})

#katsoo onko latausta vai ei
@app.route('/charge/<name>/', methods=['POST', 'GET'])
def Chartger(name):
    data = SQLhaut.stats(name)
    haku = data[0]['current_airport']
    print(haku)
    onko_lataust = SQLhaut.has_charging(haku)
    if onko_lataust == True: #onko kentällä latausta vai ei
        if request.method == 'POST':
            vastaus = request.form.get('vastaus','') #tähän vastaus
            if vastaus == "True": 
                SQLhaut.set_battery(name,100)
                return jsonify("kone ladattu")
            if vastaus == 'False':
                return jsonify("käyttäjä ei halunnut lataa konetta"  )   
        return jsonify(True)  
    else:
        return jsonify(False) 
    
@app.route('/add/buff/<name>/')
def add_buff(name):
    update = SQLhaut.update_sähkö(name)
    return jsonify(update)


@app.route('/player_exists/<n>')
def player_existss(n):
    haku = SQLhaut.player_exists(n)
    return str(haku) #älä koske

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=3000)


