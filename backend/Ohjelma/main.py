from database import mysql_connection
from calculation import distance_between_airpots, calculate_battery_usage, can_fly
from current_airport import current_airport
from update_database import update_player
from flask import Flask

connection = mysql_connection()
connection.autocommit = True 

app = Flask(__name__)

#########################################
#         Arpoo random airport          #
#########################################
def random_airport(limit=1):
    cursor = connection.cursor(dictionary=True)
    sql = """SELECT airport.ident, airport.name AS airport_name, airport.type,
    airport.iso_country, country.name AS country_name,
    latitude_deg, longitude_deg
    FROM airport JOIN country ON airport.iso_country = country.iso_country
    WHERE airport.type IN ('large_airport', 'medium_airport', 'small_airport')
    ORDER BY RAND() LIMIT %s;"""
    cursor.execute(sql, (limit,))
    tulos = cursor.fetchall()
    cursor.close()
    return tulos

#########################################
#        Hakeee pelaaja tiedot          #
#########################################
def player(name, start, battery, score):
    cursor = connection.cursor(dictionary=True) # tällä pystyy luoda pelaajan ja muuttaa sen aloitus arvoja
    sql1 = f"select * from game where player_name = '{name}';"
    cursor.execute(sql1)
    tulos = cursor.fetchall()
    if cursor.rowcount <= 0: # kattoo rivit
        sql = "INSERT INTO game (player_name, current_airport, battery, score) VALUES (%s, %s, %s, %s);"
        cursor.execute(sql, (name, start, battery, score))
        # Save starting airports to ports
        game_id = cursor.lastrowid
        sql_port = """
            INSERT INTO ports (game_id, airport_ident, visited)
            VALUES (%s, %s, %s)
            """
        cursor.execute(sql_port,(game_id, start, 0))
        connection.commit()
        cursor.close()
        return True
    else:
        cursor.close()
        return False
#########################################
#        Näyttää pelaajan akun          #
#########################################
def get_battery(player_name): # tämä näyttää pelaajan akun
    cursor = connection.cursor(dictionary=True)
    sql = "SELECT battery FROM game WHERE player_name = %s ORDER BY id DESC LIMIT 1;"
    cursor.execute(sql, (player_name,))
    tulos = cursor.fetchone()
    cursor.close()
    return tulos['battery']
#########################################
#        Hakee pelaajan tiedot          #
#########################################
def stats(player_name=None): # katsoo Pelaajan statsit
    cursor = connection.cursor(dictionary=True)
    sql = """SELECT game.player_name, game.current_airport, airport.name AS airport_name,
             country.name AS country_name, game.battery, game.score
             FROM game
             JOIN airport ON game.current_airport = airport.ident
             JOIN country ON airport.iso_country = country.iso_country"""

    if player_name: # katsoo onko pelaajan nimi annettu
        sql += " WHERE game.player_name = %s ORDER BY game.id DESC LIMIT 1;"
        cursor.execute(sql, (player_name,))
    else:
        cursor.execute(sql)

    tulos = cursor.fetchall() 
    cursor.close()

    print("\n--- PELAAJAN STATS ---")
    if tulos:
        for p in tulos:
            print(f"Pelaaja: {p['player_name']}  Lentokenttä: {p['airport_name']} ({p['current_airport']})  Maa: {p['country_name']}  Akku: {p['battery']:.0f}%  Pisteet: {p['score']}")
    else:
        print("Tietoja ei löytynyt.")
    print("----------------------")
    return tulos

#########################################
#   Muutaa pelaajan pistettä alas -1    #
#########################################
def decrease_score(player_name):
    cursor = connection.cursor()
    sql = "UPDATE game SET score = score - 1 WHERE player_name = %s"
    cursor.execute(sql, (player_name,))
    cursor.close()
####################################################
# Kattoo minkä kokoisissa lentokentissä voi lataa  #
####################################################
def has_charging(kentta):
    return kentta['type'] in ('large_airport', 'medium_airport')
#########################################
#     PÄivittäää tän hetkisen akun     #
#########################################
def set_battery(player_name, battery):
    cursor = connection.cursor()
    sql = "UPDATE game SET battery = %s WHERE player_name = %s;"
    cursor.execute(sql, (battery, player_name))
    cursor.close()
    
#############################################
#   Kysyyy pelaajalta haluuko lataa akua    #
#############################################
def offer_charging(player_name, kentta):
    akku = get_battery(player_name)

    if not has_charging(kentta):
        print("Tällä kentällä ei ole latausasemaa.")
        return

    if akku >= 100:
        print("Tällä kentällä on latausasema, mutta akku on jo täynnä.")
        return

    print("\n⚡ Tällä kentällä on latausasema!")
    print("Lataaminen maksaa 1 pisteen.")
    print(f"Akku: {akku:.0f}%")

    while True:
        vastaus = input("Ladataanko lentokone?\n1. Kyllä\n2. Ei\nValinta: ").strip()
        if vastaus == "1":
            set_battery(player_name, 100)
            decrease_score(player_name)
            print("Akku ladattu 100%!")
            print("Lataamisesta vähennettiin 1 piste.")
            break
        elif vastaus == "2":
            break
        else:
            print("Valitse 1 tai 2.")
###########################################
#  Hakee peljaan tän hekisen piste määrän #
###########################################
def get_score(player_name):
    cursor = connection.cursor(dictionary=True)
    sql = "SELECT score FROM game WHERE player_name = %s ORDER BY id DESC LIMIT 1;"
    cursor.execute(sql, (player_name,))
    result = cursor.fetchone()
    cursor.close()
    return result
#########################################
#      kattoo onko pelaaja olemassa     #
#########################################
def player_exists(name):
    cursor = connection.cursor()
    sql = "SELECT id FROM game WHERE player_name = %s;"
    cursor.execute(sql, (name,))
    tulos = cursor.fetchall()
    cursor.close()
    return len(tulos) > 0
#########################################
#              Pää ohjema               #
#########################################
def game_loop():
    print("\n\n")
    print("=" * 56)
    print("Tervetuloa pelaamaan!".center(50))
    print("ELECTRIC AIRPLANE".center(50))
    print("=" * 56)
    print("""
Ohjaat sähkölentokonetta ja matkustat oikeiden
lentokenttien välillä.

- Akku on rajallinen, joten suunnittele lennot huolella.
- Suurilla ja keskikokoisilla kentillä voit ladata akun
  (maksaa 1 pisteen).
- Tavoite: kerää 10 pistettä ennen kuin akku loppuu.
""")
    print("=" * 56)
    while True:
        Player_name = input("Syötä nimesi: ").strip()
        if not Player_name:
            print("Nimi ei voi olla tyhjä.")
            continue

        if player_exists(Player_name):
            print(f"\nPelaaja '{Player_name}' löytyi jo.")
            vastaus = input("1. Jatka vanhaa peliä\n2. Valitse toinen nimi\nValinta: ").strip()
            if vastaus == "1":
                print("\nJatketaan peliä!")
                stats(Player_name)
                break
            else:
                continue

        start = random_airport(1)
        if not start:
            print("Aloituslentokenttää ei löytynyt.")
            return
        kentta = start[0]
        player(Player_name, kentta['ident'], 100, 0)

        print("=" * 50)
        print("PELI ALKAA!".center(50))
        print("=" * 50)
        print(f"Pelaaja: {Player_name}")
        print(f"Aloituslentokenttä: {kentta['airport_name']}")
        print(f"Tunnus: {kentta['ident']}")
        print(f"Maa: {kentta['country_name']} ({kentta['iso_country']})")
        print("Akku: 100%")
        print("Pisteet: 0")
        print("=" * 50)
        break

    while True:
        vaihto_ehdot = random_airport(10)
        num = 1
        print("\nValitse lentokenttä.\n")
        for i in vaihto_ehdot:
            hhh = (i['latitude_deg'], i['longitude_deg'])
            print(f"{num} Kenttä {i['airport_name']} ({i['ident']}), Maa {i['country_name']}: etäisyys {round(distance_between_airpots(current_airport(Player_name), hhh), 2)} km.")
            num += 1
        
        valinta = int(input("\nMinkä valitset: "))
        if valinta < 1 or valinta > num:
            print(f"Valitse numero 1–{num - 1}.")
            continue

        valittu_kentta = vaihto_ehdot[valinta - 1]
        valittu_kentta_cordinaatit = (valittu_kentta['latitude_deg'], valittu_kentta['longitude_deg'])
        akku = calculate_battery_usage(distance_between_airpots(current_airport(Player_name), valittu_kentta_cordinaatit))
        nykyinen_akku = get_battery(Player_name)
        if not can_fly(nykyinen_akku, akku):
            print(f"Akku ei riitä! Lento vaatii {akku:.0f}%, sinulla on {nykyinen_akku:.0f}%.")
            print("Game Over") # if the battery is not enough it gives game oveer and break
            break

        update_player(valittu_kentta, Player_name, akku)

        
        if get_score(Player_name) >= 10: # if the player score 10 win the game
            print("=" * 50)
            print("ONNEKSI OLKOON!".center(50))
            print("VOITIT PELIN!".center(50))
            print("=" * 50)

            break
        else:
            print("=" * 50)
            print(f"Lensit kentälle {valittu_kentta['airport_name']}\nAkkua kului {akku:.0f}%")
            print(f"Pisteet tällä hetkellä: {get_score(Player_name)}")
            print(f"Akku tällä hetkellä: {get_battery(Player_name)}")
            offer_charging(Player_name, valittu_kentta)
            print("=" * 50)


#game_loop()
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
    return haku

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=3000)