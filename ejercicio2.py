accion = input("Ingrese la accion: ")
tiempo = int(input("Ingrese el tiempo en segundos: "))

#V1.0
"""
if accion == "combate" and 90 < tiempo <= 120:
    print("Victoria")

elif accion == "combate" and tiempo <= 90:
    print("Derrota")

if accion == "exploracion" and 240 <= tiempo <= 300:
    print("Descubrimiento")

elif accion == "exploracion" and tiempo <= 240:
    print("Sin hallazgos")

if accion == "interaccion" and tiempo <= 180:
    print("Mensaje Enviado")
"""

if accion == "combate":
    if 90 < tiempo <= 120:
        print("Victoria")
    elif tiempo <= 90:
        print("Derrota")

#Version Yanina
