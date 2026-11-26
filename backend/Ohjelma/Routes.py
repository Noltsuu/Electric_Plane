from flask import Flask
from flask_cors import CORS
from database import mysql_connection
from calculation import distance_between_airpots, calculate_battery_usage, can_fly
from Electric_Plane.backend.Ohjelma.SQL_haut import current_airport, player, update_player ,stats, get_battery, decrease_score, has_charging, set_battery, get_score,player_exists, random_airport, get_all_score

connection = mysql_connection()
connection.autocommit = True 

app = Flask(__name__)
CORS(app)

@app.route('/Airport_random/<int:n>')
def Airport_random(n):
    haku = random_airport(n)
    return haku

@app.route('/Stats/<n>')
def Staats(n):
    haku = stats(n)
    return haku

@app.route('/Get_score/<n>')
def Get_scoree(n):
    haku = get_score(n)
    return str(haku)

@app.route('/Get_all_score/')
def get_all_scoree():
    haku = get_all_score()
    return haku

@app.route('/player_exists/<n>')
def player_existss(n):
    haku = player_exists(n)
    return str(haku)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=3000)