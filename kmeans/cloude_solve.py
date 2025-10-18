import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

# 1. Cargar los datos
data = {
    'Jurisdicción': [
        'Ciudad Autónoma de Buenos Aires', 'Buenos Aires', 'Catamarca', 'Chaco',
        'Chubut', 'Córdoba', 'Corrientes', 'Entre Ríos', 'Formosa', 'Jujuy',
        'La Pampa', 'La Rioja', 'Mendoza', 'Misiones', 'Neuquén', 'Río Negro',
        'Salta', 'San Juan', 'San Luis', 'Santa Cruz', 'Santa Fe',
        'Santiago del Estero', 'Tierra del Fuego', 'Tucumán'
    ],
    'Viviendas_Habitadas': [
        1391258, 5970702, 131978, 368728, 213317, 1378237, 370958, 494473,
        194689, 238141, 140879, 124149, 639467, 420101, 254545, 276371,
        404504, 241436, 182886, 118047, 1273460, 311361, 65535, 493794
    ]
}

df = pd.DataFrame(data)

# 2. Preparar los datos para K-Means
# Extraer solo las columnas numéricas para el clustering
X = df[['Viviendas_Habitadas']].values

# 3. Escalar los datos (ahora solo tenemos números)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 4. Aplicar K-Means con 3 clusters
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
clusters = kmeans.fit_predict(X_scaled)

# Agregar los clusters al DataFrame
df['Cluster'] = clusters

# 5. Asignar etiquetas interpretables
# Calcular la media de viviendas por cluster para asignar etiquetas
cluster_means = df.groupby('Cluster')['Viviendas_Habitadas'].mean().sort_values()

# Crear un mapeo de clusters a etiquetas
label_mapping = {
    cluster_means.index[0]: 'Pocas viviendas',
    cluster_means.index[1]: 'Cantidad normal de viviendas',
    cluster_means.index[2]: 'Muchas viviendas'
}

df['Segmento'] = df['Cluster'].map(label_mapping)

# 6. Mostrar los resultados
print("=" * 80)
print("SEGMENTACIÓN DE JURISDICCIONES POR VIVIENDAS HABITADAS")
print("=" * 80)
print("\nResultados por jurisdicción:")
print(df[['Jurisdicción', 'Viviendas_Habitadas', 'Segmento']].to_string(index=False))

print("\n" + "=" * 80)
print("RESUMEN POR SEGMENTO")
print("=" * 80)
for segmento in ['Pocas viviendas', 'Cantidad normal de viviendas', 'Muchas viviendas']:
    jurisdicciones = df[df['Segmento'] == segmento]['Jurisdicción'].tolist()
    print(f"\n{segmento}:")
    for j in jurisdicciones:
        viviendas = df[df['Jurisdicción'] == j]['Viviendas_Habitadas'].values[0]
        print(f"  - {j}: {viviendas:,} viviendas")

# 7. Visualizar los resultados
plt.figure(figsize=(14, 8))

# Colores para cada segmento
colors = {'Pocas viviendas': 'red', 
          'Cantidad normal de viviendas': 'orange', 
          'Muchas viviendas': 'green'}

for segmento in df['Segmento'].unique():
    mask = df['Segmento'] == segmento
    plt.scatter(df[mask].index, 
               df[mask]['Viviendas_Habitadas'],
               c=colors[segmento],
               label=segmento,
               s=100,
               alpha=0.6)

plt.xlabel('Índice de Jurisdicción', fontsize=12)
plt.ylabel('Viviendas Habitadas', fontsize=12)
plt.title('Segmentación de Jurisdicciones Argentinas por Viviendas Habitadas\n(K-Means, 3 clusters)', 
          fontsize=14, fontweight='bold')
plt.legend(title='Segmento', fontsize=10)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# Gráfico alternativo más claro (barras horizontales)
plt.figure(figsize=(12, 10))
df_sorted = df.sort_values('Viviendas_Habitadas', ascending=True)
colors_list = [colors[seg] for seg in df_sorted['Segmento']]

plt.barh(df_sorted['Jurisdicción'], df_sorted['Viviendas_Habitadas'], color=colors_list)
plt.xlabel('Viviendas Habitadas', fontsize=12)
plt.ylabel('Jurisdicción', fontsize=12)
plt.title('Viviendas Habitadas por Jurisdicción - Segmentadas por K-Means', 
          fontsize=14, fontweight='bold')

# Crear leyenda personalizada
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor=colors[seg], label=seg) 
                   for seg in ['Pocas viviendas', 'Cantidad normal de viviendas', 'Muchas viviendas']]
plt.legend(handles=legend_elements, title='Segmento', loc='lower right')

plt.tight_layout()
plt.show()