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

def clasificar_edad(edad):
    if edad <= 30:
        return "Joven (≤30)"
    elif edad <= 50:
        return "Adulto (31-50)"
    else:
        return "Mayor (>50)"

df['Grupo Edad'] = df['Edad'].apply(clasificar_edad)
print("DataFrame con clasificación por edad:")
print(df)
print("\n" + "="*60 + "\n")
grupos_edad = df['Grupo Edad'].unique()
for grupo in sorted(grupos_edad):
    grupo_df = df[df['Grupo Edad'] == grupo]
    print(f"ANÁLISIS PARA GRUPO: {grupo}")
    print(f"Total de personas: {len(grupo_df)}")
    aceptaron = len(grupo_df[grupo_df['Aceptó oferta'] == 'Sí'])
    no_aceptaron = len(grupo_df[grupo_df['Aceptó oferta'] == 'No'])
    print(f"  - Aceptaron oferta: {aceptaron} ({aceptaron/len(grupo_df)*100:.1f}%)")
    print(f"  - No aceptaron oferta: {no_aceptaron} ({no_aceptaron/len(grupo_df)*100:.1f}%)")
    ids = grupo_df['ID'].tolist()
    print(f"  - IDs en este grupo: {ids}")
    print("-" * 40)

print("\nRESUMEN GENERAL:")
resumen = df.groupby('Grupo Edad').agg({
    'ID': 'count',
    'Aceptó oferta': lambda x: (x == 'Sí').sum()
}).rename(columns={'ID': 'Total', 'Aceptó oferta': 'Aceptaron oferta'})
resumen['% Aceptaron oferta'] = (resumen['Aceptaron oferta'] / resumen['Total'] * 100).round(1)
print(resumen)

print("\n" + "="*50)
print("ANÁLISIS GENERAL DE TODOS LOS DATOS")
print("="*50)
total_personas = len(df)
aceptaron_total = len(df[df['Aceptó oferta'] == 'Sí'])
no_aceptaron_total = len(df[df['Aceptó oferta'] == 'No'])
print(f"Total de personas: {total_personas}")
print(f"Aceptaron la oferta: {aceptaron_total} ({aceptaron_total/total_personas*100:.1f}%)")
print(f"No aceptaron la oferta: {no_aceptaron_total} ({no_aceptaron_total/total_personas*100:.1f}%)")
ids_aceptaron = df[df['Aceptó oferta'] == 'Sí']['ID'].tolist()
ids_no_aceptaron = df[df['Aceptó oferta'] == 'No']['ID'].tolist()
print(f"IDs que aceptaron: {ids_aceptaron}")
print(f"IDs que no aceptaron: {ids_no_aceptaron}")

def entropy(p1, p2):
    total = p1 + p2
    if total == 0 or p1 == 0 or p2 == 0:
        return 0.0
    p1 /= total
    p2 /= total
    return - (p1 * math.log2(p1) + p2 * math.log2(p2))

H_joven = entropy(0, 3)
H_adulto = entropy(4, 2)
H_mayor = entropy(1, 0)
H_division = (4/10)*H_joven + (5/10)*H_adulto + (1/10)*H_mayor
ganancia_edad = entropy_original - H_division
print("Entropía del conjunto original: ", entropy_original)
print("H_division/entropia ponderada: ", H_division)
print("Ganancia de Información con el atributo edad: ", ganancia_edad)

print("\n" + "="*50)
print("ANÁLISIS DE TENENCIA DE LÍNEA FIJA")
print("="*50)
total_personas = len(df)
con_linea = len(df[df['Tiene línea fija'] == 'Sí'])
sin_linea = len(df[df['Tiene línea fija'] == 'No'])
print(f"Total de personas: {total_personas}")
print(f"Con línea fija: {con_linea} ({con_linea/total_personas*100:.1f}%)")
print(f"Sin línea fija: {sin_linea} ({sin_linea/total_personas*100:.1f}%)")
ids_con_linea = df[df['Tiene línea fija'] == 'Sí']['ID'].tolist()
ids_sin_linea = df[df['Tiene línea fija'] == 'No']['ID'].tolist()
print(f"IDs con línea fija: {ids_con_linea}")
print(f"IDs sin línea fija: {ids_sin_linea}")
print("\n" + "-"*40)
print("ANÁLISIS CRUZADO: LÍNEA FIJA VS ACEPTACIÓN DE OFERTA")
print("-"*40)
personas_con_linea = df[df['Tiene línea fija'] == 'Sí']
aceptaron_con_linea = len(personas_con_linea[personas_con_linea['Aceptó oferta'] == 'Sí'])
print(f"De {len(personas_con_linea)} personas con línea fija:")
print(f"  - {aceptaron_con_linea} aceptaron la oferta ({aceptaron_con_linea/len(personas_con_linea)*100:.1f}%)")
personas_sin_linea = df[df['Tiene línea fija'] == 'No']
aceptaron_sin_linea = len(personas_sin_linea[personas_sin_linea['Aceptó oferta'] == 'Sí'])
print(f"De {len(personas_sin_linea)} personas sin línea fija:")
print(f"  - {aceptaron_sin_linea} aceptaron la oferta ({aceptaron_sin_linea/len(personas_sin_linea)*100:.1f}%)")

total_si = 5
aceptaron_si = 5
no_aceptaron_si = 0
p_si_si = aceptaron_si / total_si
p_no_si = no_aceptaron_si / total_si
H_si = - (p_si_si * math.log2(p_si_si) + p_no_si * math.log2(p_no_si)) if p_no_si != 0 else - (p_si_si * math.log2(p_si_si))
total_no = 5
aceptaron_no = 0
no_aceptaron_no = 5
p_si_no = aceptaron_no / total_no
p_no_no = no_aceptaron_no / total_no
H_no = - (p_si_no * math.log2(p_si_no) + p_no_no * math.log2(p_no_no)) if p_si_no != 0 else - (p_no_no * math.log2(p_no_no))
total = total_si + total_no
H_div = (total_si / total) * H_si + (total_no / total) * H_no
p_aceptaron = 5 / 10
p_no_aceptaron = 5 / 10
entropy_original = - (p_aceptaron * math.log2(p_aceptaron) + p_no_aceptaron * math.log2(p_no_aceptaron))
gain = entropy_original - H_div
print("Ganancia de información en LÍNEA FIJA: ", gain)
print("Entropía original (H_S): ", entropy_original)
print("Entropía después de la división (H_div): ", H_div)

print("\n" + "="*60)
print("CLASIFICACIÓN POR USO DE DATOS")
print("="*60)
def clasificar_uso_datos(uso):
    if uso <= 3.0:
        return "Bajo (≤3GB)"
    elif uso <= 6.0:
        return "Medio (3.1-6GB)"
    else:
        return "Alto (>6GB)"

df['Categoría Uso'] = df['Uso de datos'].apply(clasificar_uso_datos)
print("DataFrame con clasificación por uso de datos:")
print(df[['ID', 'Uso de datos', 'Categoría Uso', 'Aceptó oferta']])
print("\n")
categorias_uso = df['Categoría Uso'].unique()
for categoria in sorted(categorias_uso):
    categoria_df = df[df['Categoría Uso'] == categoria]
    print(f"ANÁLISIS PARA CATEGORÍA: {categoria}")
    print(f"Total de personas: {len(categoria_df)}")
    aceptaron = len(categoria_df[categoria_df['Aceptó oferta'] == 'Sí'])
    no_aceptaron = len(categoria_df[categoria_df['Aceptó oferta'] == 'No'])
    print(f"  - Aceptaron oferta: {aceptaron} ({aceptaron/len(categoria_df)*100:.1f}%)")
    print(f"  - No aceptaron oferta: {no_aceptaron} ({no_aceptaron/len(categoria_df)*100:.1f}%)")
    ids = categoria_df['ID'].tolist()
    print(f"  - IDs en esta categoría: {ids}")
    print("  - Detalles:")
    for _, persona in categoria_df.iterrows():
        print(f"      ID {persona['ID']}: Edad {persona['Edad']}, Uso {persona['Uso de datos']}GB, Línea fija: {persona['Tiene línea fija']}, Aceptó: {persona['Aceptó oferta']}")
    print("-" * 50)

print("\nRESUMEN POR USO DE DATOS:")
resumen_uso = df.groupby('Categoría Uso').agg({
    'ID': 'count',
    'Aceptó oferta': lambda x: (x == 'Sí').sum()
}).rename(columns={'ID': 'Total', 'Aceptó oferta': 'Aceptaron oferta'})
resumen_uso['% Aceptaron oferta'] = (resumen_uso['Aceptaron oferta'] / resumen_uso['Total'] * 100).round(1)
print(resumen_uso)

entropy_original = - (5/10 * math.log2(5/10) + 5/10 * math.log2(5/10))
def entropy(p1, p2):
    if p1 == 0 or p2 == 0:
        return 0.0
    total = p1 + p2
    p1_prob = p1 / total
    p2_prob = p2 / total
    return - (p1_prob * math.log2(p1_prob) + p2_prob * math.log2(p2_prob))

H_bajo = entropy(0, 3)
H_medio = entropy(2, 2)
H_alto = entropy(3, 0)
H_division = (3/10) * H_bajo + (4/10) * H_medio + (3/10) * H_alto
ganancia_uso_datos = entropy_original - H_division
print("Entropía del conjunto original: ", entropy_original)
print("H_division/entropia ponderada: ", H_division)
print("ganancia de información en USO DE DATOS: ", ganancia_uso_datos)