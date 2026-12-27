# 2.1 Modul Konverter Suhu dan Panjang dengan Type Hints

def celsius_ke_fahrenheit(c: float) -> float:
    return (c * 9 / 5) + 32

def fahrenheit_ke_celsius(f: float) -> float:
    return (f - 32) * 5 / 9

def celsius_ke_kelvin(c: float) -> float:
    return c + 273.15

def meter_ke_kaki(m: float) -> float:
    return m * 3.28084

def kilometer_ke_mil(km: float) -> float:
    return km * 0.621371

def sentimeter_ke_inci(cm: float) -> float:
    return cm / 2.54

if __name__ == "__main__":
    print(f"30°C = {celsius_ke_fahrenheit(30):.2f}°F | {celsius_ke_kelvin(30):.2f} K")
    print(f"1.75 m = {meter_ke_kaki(1.75):.2f} ft")
    print(f"10 km = {kilometer_ke_mil(10):.2f} mi")
    print(f"25.4 cm = {sentimeter_ke_inci(25.4):.2f} in")
