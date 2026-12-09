import random
from database import mysql_connection
from geopy.distance import geodesic
connection = mysql_connection()

#############################################
#    Katoo peljonko akkua kuluu matakasta   #
#############################################

def calculate_battery_usage(distance, Buff=0):
    if Buff == None:
        Buff = 0
    return (distance / random.randint(600, 2000)) *  (1 - Buff / 100)
#1% on 600-1200km normaalisti mutta jos puff on esim 10 se niin pääsit 1% 220km


def calculate_points(distance):
    return max(1, int(distance // random.randint(1000, 2500)))
def can_fly(battery, battery_used):
    return battery >= battery_used

def distance_between_airpots(airport1, airport2):
    return geodesic(airport1, airport2).kilometers


#puff = 10
#distance = 1000
#kulutus = (distance / 200) * (1 - puff / 100)

#print(kulutus)
