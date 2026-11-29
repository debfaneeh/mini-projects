def ohm(voltage, current, resistance):
    if [voltage, current, resistance].count("") != 1:
        print("Leave exactly one value blank!")
        return None

    if voltage == "":
        return float(current) * float(resistance)

    if current == "":
        r = float(resistance)
        if r == 0:
            print("Resistance can't be 0 when calculating current!")
            return None
        return float(voltage) / r

    i = float(current)
    if i == 0:
        print("Current can't be 0 when calculating resistance!")
        return None
    return float(voltage) / i


def divider(vin, r1, r2):
    # Returns the output voltage across R2, or None if R1 + R2 is 0.
    vin = float(vin)
    r1 = float(r1)
    r2 = float(r2)
    if r1 + r2 == 0:
        print("R1 + R2 can't be 0!")
        return None
    return vin * r2 / (r1 + r2)


def main():
    print("--- Ohm's law ---")
    voltage = input("Voltage (V), blank if unknown: ")
    current = input("Current (A), blank if unknown: ")
    resistance = input("Resistance (Ohm), blank if unknown: ")

    result = ohm(voltage, current, resistance)
    if result is not None:
        if voltage == "":
            print(f"The voltage is {result} V")
        elif current == "":
            print(f"The current is {result} A")
        else:
            print(f"The resistance is {result} Ohm(s)")

    print("--- Voltage divider ---")
    vin = input("Input voltage Vin (V): ")
    r1 = input("R1 (Ohm): ")
    r2 = input("R2 (Ohm): ")

    vout = divider(vin, r1, r2)
    if vout is not None:
        print(f"Vout is {vout} V")


if __name__ == "__main__":
    main()