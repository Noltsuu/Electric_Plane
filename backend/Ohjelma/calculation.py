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

distance = 200
battery = 100

#battery_used = calculate_battery_usage(distance)
#current_battery = battery - battery_used

#print(f"Battery used: {battery_used:.0f}%")


#if battery < battery_used:
    #print("Not enough battery!")
#else:
    #print("You can fly!")
    
#print(f"Your current battery: {current_battery:.0f}%")


helsinki = (60.3172, 24.9633)
london = (51.4700, -0.4543)

distance = geodesic(helsinki, london).kilometers

#print(f"{distance:.0f} km")
