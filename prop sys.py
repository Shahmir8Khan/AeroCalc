import math
total_current = 0

def Total_current_draw(Current_takeoff, Current_cruise, Current_land,Time_takeoff, Time_cruise, Time_landing):
    total_current = (Current_cruise * Time_cruise) + (Current_takeoff * Time_takeoff) + (Current_land * Time_landing)
    return total_current


def Required_Torque(Air_Density, Velocity, Diagonal, Rotor_n, MTOW):
    Drag = Air_Density * (Velocity**2) * 1.3 * 3.142 * (Diagonal/2)**2
    R_T = (((MTOW*2)**2 + Drag**2)**0.5) / Rotor_n 
    return R_T


def Maximum_Propeller_RPM(Diagonal,Rotor_n):
    Max_P = (((Diagonal*(math.sin(360/Rotor_n)))/2)/(math.sin((180-(360/Rotor_n))/2)) / (2 * 0.9))**0.5
    Max_RPM = (0.65 * 343 * 60) / (3.142 * Diagonal)
    return Max_P, Max_RPM


def KVxBattery_Volt(Max_RPM):
    KVxB_V = Max_RPM / 0.82
    return KVxB_V


def main():
    try:
        Air_Density = 1.2
        Velocity = float(input("Enter maximum velocity [m/s]: "))
        Diagonal = float(input("Enter diagonal length of frame [m]: "))
        Rotor_n = float(input("Enter number of motors: "))
        MTOW = float(input("Enter MTOW [g]: "))
    except ValueError:
        print("Invalid input. Please enter a numerical value.")
        return

    R_T = Required_Torque(Air_Density, Velocity, Diagonal, Rotor_n, MTOW)

    Max_P, Max_RPM = Maximum_Propeller_RPM(Diagonal,Rotor_n)

    KV_times_BattVolt = KVxBattery_Volt(Max_RPM)

    print("\n----- RESULTS -----")
    print(f"Required Torque per motor: {R_T:.2f} g")
    print(f"Maximum Propeller size: {Max_P:.2f}")
    print(f"Maximum Safe RPM: {Max_RPM:.2f} RPM")
    print(f"Required KV × Battery Voltage: {KV_times_BattVolt:.2f}\n")


if __name__ == "__main__":
    main()

