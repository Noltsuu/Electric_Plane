from flask import Flask
from database import mysql_connection
from calculation import distance_between_airpots, calculate_battery_usage, can_fly, calculate_points
from SQL_haut import current_airport, player, update_player ,stats, get_battery, decrease_score, has_charging, set_battery, get_score,player_exists, random_airport, update_buff_bensiin, check_buff_bensiin
connection = mysql_connection()
connection.autocommit = True 

app = Flask(__name__)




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
        vastaus = input("Ladataanko lentokone?\n1. Kyllä\n2. Ei\n3. Kauppa\nValinta: ").strip()
        if vastaus == "1":
            set_battery(player_name, 100)
            decrease_score(player_name)
            print("Akku ladattu 100%!")
            print("Lataamisesta vähennettiin 1 piste.")
            break
        elif vastaus == "2":
            break
        elif vastaus == "3":
            Shop()
        else:
            print("Valitse 1 tai 2 tai 3.")


def Shop(player_name):
    print("Tervetuloa kauppaan!!")
    while True:
        print("=" * 50)
        vastaus = input("1. Haluatko ostaa 2x vähemmän virtaa kuluu = 1 piste" \
        "\n2. Haluatko ostaa paremat sää olosuhteet 10% parempi sää = 1 piste" \
        "\n3. Poistu kaupasta" \
        "\nValinta: ")
        print("=" * 50)
        if vastaus == "1":
            pass
        elif vastaus == "2":
            print("2")
        else:
            return
#Shop("Test")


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

        etaisyys = distance_between_airpots(current_airport(Player_name), valittu_kentta_cordinaatit)
        akku = calculate_battery_usage(etaisyys, check_buff_bensiin(Player_name) * 10)
        pisteet = calculate_points(etaisyys)
        nykyinen_akku = get_battery(Player_name) 
    
        if not can_fly(nykyinen_akku, akku):
            print(f"Akku ei riitä! Lento vaatii {akku:.0f}%, sinulla on {nykyinen_akku:.0f}%.")
            print("Game Over") # if the battery is not enough it gives game oveer and break
            break

        update_player(valittu_kentta, Player_name, akku, pisteet)

        
        if get_score(Player_name) >= 100: # if the player score 10 win the game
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
game_loop()