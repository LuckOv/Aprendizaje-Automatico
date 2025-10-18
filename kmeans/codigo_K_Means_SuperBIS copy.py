import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import pandas as pd

# Datos simulados de clientes
clientes = [
    {'edad': 42, 'frecuencia_compra': 2, 'monto_promedio_gastado': 827.87},
    {'edad': 26, 'frecuencia_compra': 8, 'monto_promedio_gastado': 93.11},
    {'edad': 56, 'frecuencia_compra': 5, 'monto_promedio_gastado': 792.29},
    {'edad': 29, 'frecuencia_compra': 14, 'monto_promedio_gastado': 708.27},
    {'edad': 43, 'frecuencia_compra': 8, 'monto_promedio_gastado': 865.5},
    {'edad': 34, 'frecuencia_compra': 10, 'monto_promedio_gastado': 312.45},
    {'edad': 51, 'frecuencia_compra': 3, 'monto_promedio_gastado': 654.12},
    {'edad': 22, 'frecuencia_compra': 12, 'monto_promedio_gastado': 120.33},
    {'edad': 47, 'frecuencia_compra': 6, 'monto_promedio_gastado': 745.0},
    {'edad': 38, 'frecuencia_compra': 9, 'monto_promedio_gastado': 410.75},
    {'edad': 60, 'frecuencia_compra': 2, 'monto_promedio_gastado': 980.0},
    {'edad': 31, 'frecuencia_compra': 11, 'monto_promedio_gastado': 290.0},
    {'edad': 45, 'frecuencia_compra': 4, 'monto_promedio_gastado': 850.0},
    {'edad': 27, 'frecuencia_compra': 13, 'monto_promedio_gastado': 150.0},
    {'edad': 50, 'frecuencia_compra': 5, 'monto_promedio_gastado': 720.0},
    {'edad': 36, 'frecuencia_compra': 7, 'monto_promedio_gastado': 500.0},
    {'edad': 40, 'frecuencia_compra': 6, 'monto_promedio_gastado': 600.0},
    {'edad': 24, 'frecuencia_compra': 15, 'monto_promedio_gastado': 100.0},
    {'edad': 55, 'frecuencia_compra': 3, 'monto_promedio_gastado': 910.0},
    {'edad': 33, 'frecuencia_compra': 10, 'monto_promedio_gastado': 350.0},
    {'edad': 48, 'frecuencia_compra': 4, 'monto_promedio_gastado': 800.0},
    {'edad': 28, 'frecuencia_compra': 12, 'monto_promedio_gastado': 200.0},
    {'edad': 52, 'frecuencia_compra': 5, 'monto_promedio_gastado': 780.0},
    {'edad': 30, 'frecuencia_compra': 11, 'monto_promedio_gastado': 250.0},
    {'edad': 46, 'frecuencia_compra': 6, 'monto_promedio_gastado': 670.0},
    {'edad': 35, 'frecuencia_compra': 9, 'monto_promedio_gastado': 420.0},
    {'edad': 41, 'frecuencia_compra': 7, 'monto_promedio_gastado': 580.0},
    {'edad': 23, 'frecuencia_compra': 14, 'monto_promedio_gastado': 110.0},
    {'edad': 53, 'frecuencia_compra': 3, 'monto_promedio_gastado': 890.0},
    {'edad': 32, 'frecuencia_compra': 10, 'monto_promedio_gastado': 330.0},
    {'edad': 49, 'frecuencia_compra': 4, 'monto_promedio_gastado': 820.0},
    {'edad': 25, 'frecuencia_compra': 13, 'monto_promedio_gastado': 180.0},
    {'edad': 54, 'frecuencia_compra': 5, 'monto_promedio_gastado': 760.0},
    {'edad': 37, 'frecuencia_compra': 8, 'monto_promedio_gastado': 460.0},
    {'edad': 39, 'frecuencia_compra': 7, 'monto_promedio_gastado': 540.0},
    {'edad': 21, 'frecuencia_compra': 15, 'monto_promedio_gastado': 90.0},
    {'edad': 58, 'frecuencia_compra': 2, 'monto_promedio_gastado': 970.0},
    {'edad': 44, 'frecuencia_compra': 6, 'monto_promedio_gastado': 690.0},
    {'edad': 29, 'frecuencia_compra': 12, 'monto_promedio_gastado': 220.0},
    {'edad': 50, 'frecuencia_compra': 5, 'monto_promedio_gastado': 740.0},
    {'edad': 34, 'frecuencia_compra': 9, 'monto_promedio_gastado': 390.0},
    {'edad': 42, 'frecuencia_compra': 7, 'monto_promedio_gastado': 610.0},
    {'edad': 26, 'frecuencia_compra': 14, 'monto_promedio_gastado': 130.0},
    {'edad': 57, 'frecuencia_compra': 3, 'monto_promedio_gastado': 920.0},
    {'edad': 30, 'frecuencia_compra': 11, 'monto_promedio_gastado': 270.0},
    {'edad': 47, 'frecuencia_compra': 4, 'monto_promedio_gastado': 780.0},
    {'edad': 31, 'frecuencia_compra': 10, 'monto_promedio_gastado': 310.0},
    {'edad': 45, 'frecuencia_compra': 6, 'monto_promedio_gastado': 660.0},
    {'edad': 27, 'frecuencia_compra': 13, 'monto_promedio_gastado': 160.0},
    {'edad': 55, 'frecuencia_compra': 5, 'monto_promedio_gastado': 800.0}
]

# Convertir a DataFrame
df = pd.DataFrame(clientes)

# Escalar los datos
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df[['edad', 'frecuencia_compra', 'monto_promedio_gastado']])

# Aplicar K-Means con 4 clusters
kmeans = KMeans(n_clusters=4, random_state=42)
df['cluster'] = kmeans.fit_predict(X_scaled)

# Visualizar los resultados en 2D (edad vs gasto)
plt.figure(figsize=(10, 6))
for cluster in range(4):
    grupo = df[df['cluster'] == cluster]
    plt.scatter(grupo['edad'], grupo['monto_promedio_gastado'], label=f'Grupo {cluster}')
plt.xlabel('Edad')
plt.ylabel('Monto Promedio Gastado')
plt.title('Segmentación de Clientes con K-Means')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

