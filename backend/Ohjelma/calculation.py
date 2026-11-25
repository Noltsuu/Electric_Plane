from database import mysql_connection
from geopy.distance import geodesic
connection = mysql_connection()

#############################################
#    Katoo peljonko akkua kuluu matakasta   #
#############################################

def calculate_battery_usage(distance):
    return distance / 200
# 1% the plane will travel 200km 

def can_fly(battery, battery_used):
    return battery >= battery_used

def distance_between_airpots(airport1, airport2):
    return geodesic(airport1, airport2).kilometers



