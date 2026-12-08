from flask import Flask
from database import mysql_connection
connection = mysql_connection()
connection.autocommit = True 

class SQLhaut:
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

    ###########################################################
    #      Hakee lentokentän missä pelaaja tällä hetkellä on  #
    ###########################################################
    def current_airport(Player_name):
        sql = "SELECT latitude_deg, longitude_deg FROM airport JOIN game ON game.current_airport = airport.ident WHERE player_name = %s"
        cursor = connection.cursor(dictionary=True)
        cursor.execute(sql, (Player_name,))
        tulos = cursor.fetchone()
        cursor.close()
        return (tulos['latitude_deg'], tulos['longitude_deg'])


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
    #       Päivittää pelaajan tiedot       #
    #########################################
    def update_player(kentta, player_name, akku, pisteet):
        cursor = connection.cursor(dictionary=True)
        sql = f"UPDATE game SET current_airport = '{kentta['ident']}', battery = battery - {akku}, score = score + {pisteet} WHERE player_name = '{player_name}'" # udatee pelaajan kentän, akun ja pisteet
        cursor.execute(sql)
        sql_port = "UPDATE ports SET airport_ident = %s, visited = visited + 1 WHERE game_id = (SELECT id FROM game WHERE player_name = %s ORDER BY id DESC LIMIT 1)"
        cursor.execute(sql_port, (kentta['ident'], player_name))
        connection.commit()
        cursor.close()


    #########################################
    #        Näyttää pelaajan akun          #
    #########################################
    def get_battery(player_name): # tämä näyttää pelaajan akun
        cursor = connection.cursor(dictionary=True)
        sql = "SELECT battery FROM game WHERE player_name = %s ORDER BY id DESC LIMIT 1;"
        cursor.execute(sql, (player_name,))
        tulos = cursor.fetchone()
        cursor.close()
        return tulos


    #########################################
    #        Hakee pelaajan tiedot          #
    #########################################
    def stats(player_name=None): # katsoo Pelaajan statsit
        cursor = connection.cursor(dictionary=True)
        sql = """SELECT game.player_name, 
            game.current_airport, 
            airport.name AS airport_name,
            airport.type AS airport_type,
            airport.latitude_deg,
            airport.longitude_deg,
            country.name AS country_name, 
            game.battery, 
            game.score,
            game.Buff_sahko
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
    
    def has_charging(icao):
        sql = "SELECT type FROM airport WHERE ident = %s"
        cursor = connection.cursor(dictionary=True)  
        cursor.execute(sql, (icao,))
        kentta = cursor.fetchone()
        if not kentta:
            return False
        return kentta['type'] in ('large_airport', 'medium_airport')
    
    #########################################
    #     PÄivittäää tän hetkisen akun     #
    #########################################
    def set_battery(player_name, battery):
        cursor = connection.cursor()
        sql = "UPDATE game SET battery = %s WHERE player_name = %s;"
        cursor.execute(sql, (battery, player_name))
        cursor.close()

    ###########################################
    #  Hakee peljaan tän hekisen piste määrän #
    ###########################################
    def get_score(player_name):
        cursor = connection.cursor(dictionary=True)
        sql = "SELECT score FROM game WHERE player_name = %s ORDER BY id DESC LIMIT 1;"
        cursor.execute(sql, (player_name,))
        result = cursor.fetchone()
        cursor.close()
        return result['score']

    #############################################
    #  Hakee pelaajien tän hekisen piste määrät #
    #############################################
    def get_all_score(limit=5):
        cursor = connection.cursor(dictionary=True)
        sql = "SELECT player_name, score FROM game ORDER BY score DESC LIMIT 5;"
        cursor.execute(sql)
        result = cursor.fetchall()
        cursor.close()
        print(result)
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
    #      Päivittää Buff-sähkö             #
    #########################################
    def update_sähkö(player_name):
        score = SQLhaut.get_score(player_name)
        if score > 0:
            SQLhaut.decrease_score(player_name)
            cursor = connection.cursor()
            sql = "UPDATE game SET `Buff_sahko` = `Buff_sahko` + 1 WHERE player_name = %s"
            cursor.execute(sql, (player_name,))
            connection.commit()
            cursor.close()
            return True
        else:
            return "sinulla ei oo tarpeeksi scorea"

    #########################################
    #           Ostaa Buff-sähkön           #
    #########################################
    def osta_buff(player_name):
        cursor = connection.cursor()
        sql = """UPDATE game
                 SET score = score - 15, 
                 `Buff_sahko` = `Buff_sahko` + 1
                 WHERE 
                 player_name = %s AND score > 0"""
        cursor.execute(sql, (player_name,))
        onnistui = cursor.rowcount > 0
        connection.commit()
        cursor.close()
        if onnistui:
            return True
        return "sinulla ei oo tarpeeksi scorea"