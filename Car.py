import sys


if len(sys.argv) == 4:
    script_name = sys.argv[0]
    distance = float(sys.argv[1])
    speed = float(sys.argv[2])
    road_type = sys.argv[3].lower()
else:
    # Default values if no arguments passed
    distance = 100.0
    speed = 50.0
    road_type = "city"

# Fuel consumption rates (km per liter)
if road_type == "highway":
    mileage = 20   # better mileage
elif road_type == "city":
    mileage = 15   # average mileage
elif road_type == "offroad":
    mileage = 10   # worst mileage
else:
    print("Invalid road type! Use: highway, city, or offroad.")
    sys.exit()

# Calculate trip time
trip_time_hours = distance / speed

# Calculate fuel usage
fuel_used = distance / mileage

print("Distance (km):", distance)
print("Speed (km/h):", speed)
print("Road Type:", road_type)
print("Estimated Trip Time (hours):", trip_time_hours)
print("Estimated Fuel Used (liters):", fuel_used)
