from database import mysql_connection
connection = mysql_connection()
connection.autocommit = True 
###########################################################
#      Hakee lentokentän missä pelaaja tällä hetkellä on  #
###########################################################
def current_airport(Player_name):
    sql = f"""SELECT latitude_deg, longitude_deg FROM airport JOIN game ON game.current_airport = airport.ident WHERE player_name = '{Player_name}'"""
    cursor = connection.cursor(dictionary=True)
    cursor.execute(sql)
    Tanhetkinen = cursor.fetchall()
    cursor.close()
    Tanhetkinen = Tanhetkinen[0]
    Tanhetkinen = (Tanhetkinen['latitude_deg'], Tanhetkinen['longitude_deg'])
    return Tanhetkinen