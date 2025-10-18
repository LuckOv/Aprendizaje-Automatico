#Algoritmo Foil
# Definición del conjunto de datos de ejemplo para demostrar el algoritmo FOIL
datos = [
{"edad": 20, "ocupacion": "estudiante", "educacion": "secundaria", 
"alumno": True}, 
{"edad": 22, "ocupacion": "estudiante", "educacion": "terciario", 
"alumno": True}, 
{"edad": 19, "ocupacion": "estudiante", "educacion": "terciario", 
"alumno": True}, 
{"edad": 35, "ocupacion": "ingeniero", "educacion": "universidad", 
"alumno": False}, 
{"edad": 40, "ocupacion": "profesor", "educacion": "maestria", "alumno": 
False}, 
{"edad": 28, "ocupacion": "administrativo", "educacion": "universidad", 
"alumno": False}, 
{"edad": 21, "ocupacion": "estudiante", "educacion": "terciario", 
"alumno": True}, 
{"edad": 23, "ocupacion": "estudiante", "educacion": "universidad", 
"alumno": False}, 
] 
# Separar ejemplos positivos y negativos 
positivos = [p for p in datos if p["alumno"]] 
negativos = [p for p in datos if not p["alumno"]]  
 
# Algoritmo FOIL simplificado: inducir condiciones que aparecen en positivos pero no en negativos
def inducir_regla(positivos, negativos):
    atributos = ["edad", "ocupacion", "educacion"]
    regla = {}
 
    for atributo in atributos: 
        valores_pos = set(p[atributo] for p in positivos) 
        valores_neg = set(p[atributo] for p in negativos) 
 
# Para edad, usamos valores numéricos, así que buscamos intersección mínima 
        if atributo == "edad": 
            valores_validos = [v for v in valores_pos if v not in valores_neg] 
        else: 
            valores_validos = list(valores_pos - valores_neg) 
 
        if valores_validos: 
            regla[atributo] = valores_validos 
 
    return regla 
 
# Ejecutar el algoritmo 
regla_inducida = inducir_regla(positivos, negativos) 
 
# Mostrar la regla 
print("Regla inducida para identificar a un alumno:") 
for atributo, valores in regla_inducida.items(): 
    print(f"- {atributo} debe ser uno de: {valores}")

# Sección: Cálculo de la Ganancia FOIL
# Esta sección demuestra cómo calcular la ganancia FOIL para una condición específica.
import math
# Datos 
datos = [ 
{"edad": 20, "ocupacion": "estudiante", "educacion": "secundaria", "alumno": True}, 
{"edad": 22, "ocupacion": "estudiante", "educacion": "terciario", "alumno": True}, 
{"edad": 19, "ocupacion": "estudiante", "educacion": "terciario", "alumno": True}, 
{"edad": 35, "ocupacion": "ingeniero", "educacion": "universidad", "alumno": False}, 
{"edad": 40, "ocupacion": "profesor", "educacion": "maestria", "alumno":
 False}, 
{"edad": 28, "ocupacion": "administrativo", "educacion": "universidad", "alumno": False}, 
{"edad": 21, "ocupacion": "estudiante", "educacion": "terciario", "alumno": True}, 
{"edad": 23, "ocupacion": "estudiante", "educacion": "universidad", "alumno": False}, 
] 
# Valores antes de aplicar la condición 
P = sum(1 for d in datos if d["alumno"]) 
N = sum(1 for d in datos if not d["alumno"]) 
# Aplicar condición: ocupación == "estudiante" 
filtrados = [d for d in datos if d["ocupacion"] == "estudiante"] 
p = sum(1 for d in filtrados if d["alumno"]) 
n = sum(1 for d in filtrados if not d["alumno"])

# Cálculo FOIL Gain
def log2_safe(x):
    return math.log2(x) if x > 0 else float('-inf')
foil_gain = p * (log2_safe(p / (p + n)) - log2_safe(P / (P + N))) 
# Mostrar resultados 
print(f"P = {P}, N = {N}") 
print(f"p = {p}, n = {n}") 
print(f"p / (p + n) = {p / (p + n):.3f}") 
print(f"P / (P + N) = {P / (P + N):.3f}") 
print(f"log2(p / (p + n)) = {log2_safe(p / (p + n)):.3f}") 
print(f"log2(P / (P + N)) = {log2_safe(P / (P + N)):.3f}") 
print(f"FOIL Gain = {foil_gain:.3f}")

# Ejercicio 1: Inducción de reglas para empleados en formación

datos = [ 
{"edad": 22, "departamento": "IT", "nivel_educativo": "terciario", "en_formacion": True}, 
{"edad": 24, "departamento": "IT", "nivel_educativo": "universitario", "en_formacion": True}, 
{"edad": 21, "departamento": "RRHH", "nivel_educativo": "terciario", "en_formacion": True}, 
{"edad": 35, "departamento": "IT", "nivel_educativo": "universitario", "en_formacion": False}, 
{"edad": 40, "departamento": "Finanzas", "nivel_educativo": "maestría", "en_formacion": False}, 
{"edad": 29, "departamento": "RRHH", "nivel_educativo": "universitario", "en_formacion": False}, 
{"edad": 23, "departamento": "IT", "nivel_educativo": "terciario", "en_formacion": True}, 
{"edad": 38, "departamento": "Finanzas", "nivel_educativo": "universitario", "en_formacion": False}]

# Separar ejemplos positivos y negativos 
positivos = [p for p in datos if p["en_formacion"]] 
negativos = [p for p in datos if not p["en_formacion"]]  
 
# Algoritmo FOIL simplificado: inducir condiciones que aparecen en positivos pero no en negativos
def inducir_regla(positivos, negativos):
    """
    Induce una regla simple basada en atributos que distinguen ejemplos positivos de negativos.

    Args:
        positivos (list): Lista de diccionarios representando ejemplos positivos.
        negativos (list): Lista de diccionarios representando ejemplos negativos.

    Returns:
        dict: Diccionario con atributos y sus valores válidos que aparecen solo en positivos.
    """
    atributos = ["edad", "departamento", "nivel_educativo"] #acá no agrego en_formacion xq ese atributo es el que uso para consturir la regla.
    regla = {}
 
    for atributo in atributos: 
        valores_pos = set(p[atributo] for p in positivos) 
        valores_neg = set(p[atributo] for p in negativos) 
 
# Para edad, usamos valores numéricos, así que buscamos intersección mínima 
        if atributo == "departamento": 
            valores_validos = [v for v in valores_pos if v not in valores_neg] 
        else: 
            valores_validos = list(valores_pos - valores_neg) 
 
        if valores_validos: 
            regla[atributo] = valores_validos 
 
    return regla 
 
# Ejecutar el algoritmo 
regla_inducida = inducir_regla(positivos, negativos) 
 
# Mostrar la regla 
print("Regla inducida para identificar empleados en formación:") 
for atributo, valores in regla_inducida.items(): 
    print(f"- {atributo} debe ser uno de: {valores}")

"""
#Respuestas
1. No hay ningún departamente exclusivo en postivo
2. La edad debe ser 21, 22, 23, 24
3. El nivel educativo debe ser terciario
"""

# Ejercicio: Cálculo de Ganancia FOIL con atributo 'nivel_educativo'
# Se calcula la ganancia FOIL al aplicar la condición nivel_educativo == "terciario"
datos = [ 
{"edad": 22, "departamento": "IT", "nivel_educativo": "terciario", "en_formacion": True}, 
{"edad": 24, "departamento": "IT", "nivel_educativo": "universitario", "en_formacion": True}, 
{"edad": 21, "departamento": "RRHH", "nivel_educativo": "terciario", "en_formacion": True}, 
{"edad": 35, "departamento": "IT", "nivel_educativo": "universitario", "en_formacion": False}, 
{"edad": 40, "departamento": "Finanzas", "nivel_educativo": "maestría", "en_formacion": False}, 
{"edad": 29, "departamento": "RRHH", "nivel_educativo": "universitario", "en_formacion": False}, 
{"edad": 23, "departamento": "IT", "nivel_educativo": "terciario", "en_formacion": True}, 
{"edad": 38, "departamento": "Finanzas", "nivel_educativo": "universitario", "en_formacion": False}]

# Valores antes de aplicar la condición 
P = sum(1 for d in datos if d["en_formacion"]) 
N = sum(1 for d in datos if not d["en_formacion"]) 

# Aplicar condición: ocupación == "estudiante" 
filtrados = [d for d in datos if d["nivel_educativo"] == "terciario"] 
p = sum(1 for d in filtrados if d["en_formacion"]) 
n = sum(1 for d in filtrados if not d["en_formacion"])

# Cálculo FOIL Gain
def log2_safe(x):
    """
    Calcula el logaritmo en base 2 de manera segura, retornando -inf para valores <= 0.

    Args:
        x (float): Valor para calcular el logaritmo.

    Returns:
        float: Logaritmo en base 2 de x, o -inf si x <= 0.
    """
    return math.log2(x) if x > 0 else float('-inf')
foil_gain = p * (log2_safe(p / (p + n)) - log2_safe(P / (P + N))) 
# Mostrar resultados 
print(f"P = {P}, N = {N}") 
print(f"p = {p}, n = {n}") 
print(f"p / (p + n) = {p / (p + n):.3f}") 
print(f"P / (P + N) = {P / (P + N):.3f}") 
print(f"log2(p / (p + n)) = {log2_safe(p / (p + n)):.3f}") 
print(f"log2(P / (P + N)) = {log2_safe(P / (P + N)):.3f}") 
print(f"FOIL Gain = {foil_gain:.3f}") 

# Ejercicio: Cálculo de Ganancia FOIL con atributo 'edad'
# Se calcula la ganancia FOIL al aplicar la condición edad <= 23
datos = [ 
{"edad": 22, "departamento": "IT", "nivel_educativo": "terciario", "en_formacion": True}, 
{"edad": 24, "departamento": "IT", "nivel_educativo": "universitario", "en_formacion": True}, 
{"edad": 21, "departamento": "RRHH", "nivel_educativo": "terciario", "en_formacion": True}, 
{"edad": 35, "departamento": "IT", "nivel_educativo": "universitario", "en_formacion": False}, 
{"edad": 40, "departamento": "Finanzas", "nivel_educativo": "maestría", "en_formacion": False}, 
{"edad": 29, "departamento": "RRHH", "nivel_educativo": "universitario", "en_formacion": False}, 
{"edad": 23, "departamento": "IT", "nivel_educativo": "terciario", "en_formacion": True}, 
{"edad": 38, "departamento": "Finanzas", "nivel_educativo": "universitario", "en_formacion": False}]

# Valores antes de aplicar la condición 
P = sum(1 for d in datos if d["en_formacion"]) 
N = sum(1 for d in datos if not d["en_formacion"]) 

# Aplicar condición: ocupación == "estudiante" 
filtrados = [d for d in datos if d["edad"] <= 23] 
p = sum(1 for d in filtrados if d["en_formacion"]) 
n = sum(1 for d in filtrados if not d["en_formacion"])

# Cálculo FOIL Gain
def log2_safe(x):
    """
    Calcula el logaritmo en base 2 de manera segura, retornando -inf para valores <= 0.

    Args:
        x (float): Valor para calcular el logaritmo.

    Returns:
        float: Logaritmo en base 2 de x, o -inf si x <= 0.
    """
    return math.log2(x) if x > 0 else float('-inf')
foil_gain = p * (log2_safe(p / (p + n)) - log2_safe(P / (P + N))) 
# Mostrar resultados 
print(f"P = {P}, N = {N}") 
print(f"p = {p}, n = {n}") 
print(f"p / (p + n) = {p / (p + n):.3f}") 
print(f"P / (P + N) = {P / (P + N):.3f}") 
print(f"log2(p / (p + n)) = {log2_safe(p / (p + n)):.3f}") 
print(f"log2(P / (P + N)) = {log2_safe(P / (P + N)):.3f}") 
print(f"FOIL Gain = {foil_gain:.3f}") 