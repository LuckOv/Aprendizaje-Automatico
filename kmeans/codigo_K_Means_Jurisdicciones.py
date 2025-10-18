import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.decomposition import PCA
import pandas as pd
import numpy as np

# Datos de las jurisdicciones y cantidad de viviendas
data = [
    {"jurisdicción": "Ciudad Autónoma de Buenos Aires", "viviendas": 1391258},
    {"jurisdicción": "Buenos Aires", "viviendas": 5970702},
    {"jurisdicción": "Catamarca", "viviendas": 131978},
    {"jurisdicción": "Chaco", "viviendas": 368728},
    {"jurisdicción": "Chubut", "viviendas": 213317},
    {"jurisdicción": "Córdoba", "viviendas": 1378237},
    {"jurisdicción": "Corrientes", "viviendas": 370958},
    {"jurisdicción": "Entre Ríos", "viviendas": 494473},
    {"jurisdicción": "Formosa", "viviendas": 194689},
    {"jurisdicción": "Jujuy", "viviendas": 238141},
    {"jurisdicción": "La Pampa", "viviendas": 140879},
    {"jurisdicción": "La Rioja", "viviendas": 124149},
    {"jurisdicción": "Mendoza", "viviendas": 639467},
    {"jurisdicción": "Misiones", "viviendas": 420101},
    {"jurisdicción": "Neuquén", "viviendas": 254545},
    {"jurisdicción": "Río Negro", "viviendas": 276371},
    {"jurisdicción": "Salta", "viviendas": 404504},
    {"jurisdicción": "San Juan", "viviendas": 241436},
    {"jurisdicción": "San Luis", "viviendas": 182886},
    {"jurisdicción": "Santa Cruz", "viviendas": 118047},
    {"jurisdicción": "Santa Fe", "viviendas": 1273460},
    {"jurisdicción": "Santiago del Estero", "viviendas": 311361},
    {"jurisdicción": "Tierra del Fuego, Antártida e Islas del Atlántico Sur", "viviendas": 65535},
    {"jurisdicción": "Tucumán", "viviendas": 493794}
]

# Convertir a DataFrame
df = pd.DataFrame(data)

X=df[['viviendas']].values

# Escalar los datos
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Aplicar el método del codo para encontrar el número óptimo de clústeres
inertia_values = []
k_values = range(1, 11)
for k in k_values:
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(X)
    inertia_values.append(kmeans.inertia_)
# Trazar el gráfico del codo
plt.figure(figsize=(8, 5))
plt.plot(k_values, inertia_values, marker='o')
plt.title('Método del Codo para determinar K óptimo')
plt.xlabel('Número de Clusters (K)')
plt.ylabel('Inercia')
plt.grid(True)
plt.xticks(k_values)
plt.show()

# Aplicar K-Means con 4 clusters
kmeans = KMeans(n_clusters=3, random_state=42)
df['cluster'] = kmeans.fit_predict(X_scaled)

# Visualizar los resultados en 2D (edad vs gasto)
plt.figure(figsize=(10, 6))
for cluster in range(3):
    grupo = df[df['cluster'] == cluster]
    plt.scatter(grupo['jurisdicción'], grupo['viviendas'], label=f'Grupo {cluster}')
# Rotar las etiquetas del eje x a 45 grados
plt.xticks(rotation=90)
plt.xlabel('jurisdicción')
plt.ylabel('viviendas')
plt.title('Segmentación de Viviendas con K-Means')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()


