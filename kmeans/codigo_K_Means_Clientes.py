import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
# Paso 1: Generar datos simulados (edad y gasto mensual de clientes)
X, y_true = make_blobs(n_samples=300, centers=4, cluster_std=1.0, random_state=42)
# Paso 2: Aplicar K-Means con el número óptimo de clusters (K=4)
kmeans = KMeans(n_clusters=4, random_state=42)
kmeans.fit(X)
# Paso 3: Obtener las etiquetas de los clusters y los centroides
labels = kmeans.labels_
centroids = kmeans.cluster_centers_
# Paso 4: Visualizar los resultados
plt.figure(figsize=(8, 6))
plt.scatter(X[:, 0], X[:, 1], c=labels, cmap='viridis', s=50, alpha=0.6)
plt.scatter(centroids[:, 0], centroids[:, 1], c='red', s=200, marker='X', label='Centroides')
plt.title("Agrupamiento de clientes con K-Means (K=4)")
plt.xlabel("Edad simulada")
plt.ylabel("Gasto mensual simulado")
plt.legend()
plt.grid(True)
plt.show()