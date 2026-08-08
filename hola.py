nombre = input("¿Cómo te llamas ?")
edad = int(input("¿Cuántos años tienes ?"))
ciudad = input("¿En qué ciudad vives ?")
print("Nombre:" , nombre)
print("Edad:" , edad)
print("Ciudad:" , ciudad)
if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")