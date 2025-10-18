import pandas as pd
import matplotlib.pyplot as plt
import math


datos = [
    {'ID': 1, 'Edad': 24, 'Uso de datos': 2.5, 'Tiene línea fija': 'No', 'Aceptó oferta': 'No'},
    {'ID': 2, 'Edad': 38, 'Uso de datos': 6.0, 'Tiene línea fija': 'Sí', 'Aceptó oferta': 'Sí'},
    {'ID': 3, 'Edad': 29, 'Uso de datos': 3.0, 'Tiene línea fija': 'No', 'Aceptó oferta': 'No'},
    {'ID': 4, 'Edad': 45, 'Uso de datos': 8.0, 'Tiene línea fija': 'Sí', 'Aceptó oferta': 'Sí'},
    {'ID': 5, 'Edad': 52, 'Uso de datos': 7.5, 'Tiene línea fija': 'Sí', 'Aceptó oferta': 'Sí'},
    {'ID': 6, 'Edad': 33, 'Uso de datos': 4.0, 'Tiene línea fija': 'No', 'Aceptó oferta': 'No'},
    {'ID': 7, 'Edad': 41, 'Uso de datos': 5.5, 'Tiene línea fija': 'Sí', 'Aceptó oferta': 'Sí'},
    {'ID': 8, 'Edad': 27, 'Uso de datos': 2.0, 'Tiene línea fija': 'No', 'Aceptó oferta': 'No'},
    {'ID': 9, 'Edad': 36, 'Uso de datos': 6.5, 'Tiene línea fija': 'Sí', 'Aceptó oferta': 'Sí'},
    {'ID': 10, 'Edad': 31, 'Uso de datos': 3.5, 'Tiene línea fija': 'No', 'Aceptó oferta': 'No'}
]

df = pd.DataFrame(datos)

plt.figure(figsize=(10, 4))
ax = plt.subplot(111, frame_on=False)
ax.xaxis.set_visible(False)
ax.yaxis.set_visible(False)
tabla = pd.plotting.table(ax, df, loc='center', cellLoc='center', colWidths=[0.1, 0.1, 0.15, 0.2, 0.2])
tabla.auto_set_font_size(False)
tabla.set_fontsize(10)
tabla.scale(1.2, 1.2)
plt.title('Datos de Clientes y Aceptación de Ofertas', pad=20)
plt.show()

total = 10
aceptaron_oferta = 5
no_aceptaron = 5
p_si = aceptaron_oferta / total
p_no = no_aceptaron / total
entropy_original = - (p_si * math.log2(p_si) + p_no * math.log2(p_no))
print(f"Entropía del conjunto original: {entropy_original:.3f}")

# CORRECCIÓN 1: Función entropy única y robusta
def entropy(p1, p2):
    """
    Calcula la entropía para dos clases
    p1: conteo de clase 1 (Sí)
    p2: conteo de clase 2 (No)
    """
    total = p1 + p2
    if total == 0:
        return 0.0
    
    p1_prob = p1 / total
    p2_prob = p2 / total
    
    entropy_val = 0.0
    if p1_prob > 0:
        entropy_val -= p1_prob * math.log2(p1_prob)
    if p2_prob > 0:
        entropy_val -= p2_prob * math.log2(p2_prob)
    
    return entropy_val

# CORRECCIÓN 2: Cálculo correcto para Edad
print("\n" + "="*50)
print("CÁLCULO CORREGIDO - ATRIBUTO EDAD")
print("="*50)

# Distribución CORRECTA basada en los datos reales
H_joven = entropy(0, 3)    # 3 personas: 0 Sí, 3 No
H_adulto = entropy(4, 2)   # 6 personas: 4 Sí, 2 No  
H_mayor = entropy(1, 0)    # 1 persona: 1 Sí, 0 No

# Pesos CORRECTOS
H_division_edad = (3/10)*H_joven + (6/10)*H_adulto + (1/10)*H_mayor
ganancia_edad_corregida = entropy_original - H_division_edad

print(f"Entropía Joven (0 Sí, 3 No): {H_joven:.4f}")
print(f"Entropía Adulto (4 Sí, 2 No): {H_adulto:.4f}")
print(f"Entropía Mayor (1 Sí, 0 No): {H_mayor:.4f}")
print(f"Entropía ponderada EDAD: {H_division_edad:.4f}")
print(f"Ganancia de Información EDAD (corregida): {ganancia_edad_corregida:.4f}")

# CORRECCIÓN 3: Cálculo robusto para "Tiene línea fija"
print("\n" + "="*50)
print("CÁLCULO CORREGIDO - LÍNEA FIJA")
print("="*50)

H_si_correcto = entropy(5, 0)  # 5 Sí, 0 No
H_no_correcto = entropy(0, 5)  # 0 Sí, 5 No
H_div_linea = (5/10) * H_si_correcto + (5/10) * H_no_correcto
ganancia_linea_corregida = entropy_original - H_div_linea

print(f"Entropía 'Sí' (5 Sí, 0 No): {H_si_correcto:.4f}")
print(f"Entropía 'No' (0 Sí, 5 No): {H_no_correcto:.4f}")
print(f"Entropía ponderada LÍNEA: {H_div_linea:.4f}")
print(f"Ganancia de Información LÍNEA (corregida): {ganancia_linea_corregida:.4f}")

# RESUMEN FINAL CORREGIDO
print("\n" + "="*60)
print("RESUMEN FINAL CORREGIDO - GANANCIAS DE INFORMACIÓN")
print("="*60)
print(f"Tiene línea fija: {ganancia_linea_corregida:.4f}")
print(f"Edad: {ganancia_edad_corregida:.4f}")
print(f"Uso de datos: {ganancia_uso_datos:.4f}")

# Determinar el mejor atributo
ganancias = {
    'Tiene línea fija': ganancia_linea_corregida,
    'Edad': ganancia_edad_corregida, 
    'Uso de datos': ganancia_uso_datos
}
mejor_atributo = max(ganancias, key=ganancias.get)
print(f"\nMEJOR ATRIBUTO PARA DIVIDIR: {mejor_atributo}")