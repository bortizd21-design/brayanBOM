

def convertir_temperatura(celsius):
    
    fahrenheit = (celsius * 9/5) + 32
    kelvin = celsius + 273.15
    return fahrenheit, kelvin

f, k = convertir_temperatura(25)
print("25°C en Fahrenheit:", f)
print("25°C en Kelvin:", k)

f, k = convertir_temperatura(0)
print("0°C en Fahrenheit:", f)
print("0°C en Kelvin:", k)


