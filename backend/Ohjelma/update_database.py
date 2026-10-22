from database import mysql_connection

connection = mysql_connection()
connection.autocommit = True 
#########################################
#       Päivittää pelaajan tiedot       #
#########################################
def update_player(kentta, player_name, akku):
    cursor = connection.cursor(dictionary=True)
    sql = f"UPDATE game SET current_airport = '{kentta['ident']}', battery = battery - {akku}, score = score +1 WHERE player_name = '{player_name}'" # udatee pelaajan kentän, akun ja pisteet
    cursor.execute(sql)
    sql_port = "UPDATE ports SET airport_ident = %s, visited = visited + 1 WHERE game_id = (SELECT id FROM game WHERE player_name = %s ORDER BY id DESC LIMIT 1)"
    cursor.execute(sql_port, (kentta['ident'], player_name))
    connection.commit()
    cursor.close()


