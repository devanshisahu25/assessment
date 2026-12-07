# Temperature Converter Application
# Author: devanshi

def c_to_f(celsius):
    return round((celsius * 9 / 5) + 32, 2)

def f_to_c(fahrenheit):
    return round((fahrenheit - 32) * 5 / 9, 2)

def c_to_k(celsius):
    return round(celsius + 273.15, 2)

if __name__ == "__main__":
    user = "devanshi"
    print(f"Welcome, {user}! Temperature Converter App")
    print("25 C to Fahrenheit:", c_to_f(25))
    print("77 F to Celsius:", f_to_c(77))
    print("25 C to Kelvin:", c_to_k(25))
print("Temporary debug line")
