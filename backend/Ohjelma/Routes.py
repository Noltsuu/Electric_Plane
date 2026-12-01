from flask import Flask, jsonify
from flask_cors import CORS
from database import mysql_connection
from calculation import distance_between_airpots, calculate_battery_usage, can_fly, calculate_points
from SQL_haut import SQLhaut

connection = mysql_connection() 
connection.autocommit = True 

app = Flask(__name__)
CORS(app)

@app.route('/Start/<name>')
def start(name):
    start = SQLhaut.random_airport()[0]
    start_airport = start["ident"]
    tulos = SQLhaut.player(name, start_airport, 100, 0)
    return jsonify({"Pelaaja luotu": tulos})

@app.route('/Stats/<n>')
def Staats(n):
    haku = SQLhaut.stats(n)
    return jsonify(haku)

@app.route('/Leaderboard/')
def leaderboard():
    haku = SQLhaut.get_all_score()
    return jsonify(haku)


@app.route('/options/<name>/')
def options(name):
    kohteet = SQLhaut.random_airport(6)
    akku_kulu = calculate_battery_usage(name)
    pisteet = calculate_points()
    return jsonify({"kohteet": kohteet,"akku_kulu": akku_kulu,"pisteet": pisteet})
    

@app.route('/player_exists/<n>')
def player_existss(n):
    haku = SQLhaut.player_exists(n)
    return str(haku) #älä koske

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=3000)