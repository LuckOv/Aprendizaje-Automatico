import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
#Simular un conjunto de datos realista: clientes con edad y gasto mensual.
#Generaremos 300 muestras agrupadas en 4 centros
X, _ = make_blobs(n_samples=300, centers=4, cluster_std=1.5, random_state=42)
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