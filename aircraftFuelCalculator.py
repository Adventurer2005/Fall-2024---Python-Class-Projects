import math

def get_fuel(framework, time):
    if framework.upper() == "VFR":
        return math.ceil((9.5*(time+.5))*10)/10
    elif framework.upper() == "IFR":
        return math.ceil((9.5*(time+.75))*10)/10
    else:
        print("Huh?")
        return 0

print("Piper Cherokee 180 Airvraft Fuel Calculator")
again = "y"
while again.lower() == "y":
    framework = input("\nEnter flight framework (VFR or IFR): ")
    while framework.upper() != "VFR" and framework.upper() != "IFR":
        print(f"\"{framework}\" is not \"VFR\" or \"IFR.\"")
        framework = input("Enter flight framework (VFR or IFR): ")
    distance = float(input("Distance in nautical miles: "))
    time = distance/129
    hour = math.floor(time)
    minute = int((time-hour)*60)
    fuel = get_fuel(framework, time)
    print("Flight time:", hour, "hour(s) and", minute, "minutes(s)")
    if fuel > 50:
        print("*Required fuel:", fuel, "gallons")
        print("\nWARNING: Fuel has reached over the capacity of 50 gallons")
    else:
        print("Required fuel:", fuel, "gallons")
    again = input("\nContinue? (y/n): ")