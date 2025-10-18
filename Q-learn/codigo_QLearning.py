import numpy as np
import matplotlib.pyplot as plt

# Función para elegir acción (exploración vs explotación)
def elegir_accion(estado):
    if np.random.rand() < epsilon:
        return np.random.choice([0, 1])  # explorar
    else:
        return np.argmax(Q[estado])      # explotar

# Función para simular el entorno
def paso(estado, accion):
    if actions[accion] == 'derecha':
        nuevo_estado = min(estado + 1, n_states - 1)
    else:
        nuevo_estado = max(estado - 1, 0)
    recompensa = 1 if nuevo_estado == n_states - 1 else 0
    return nuevo_estado, recompensa

# Parámetros del entorno
n_states = 6  # número de casillas (0 a 5)
actions = ['izquierda', 'derecha']
epsilon = 0.3  # probabilidad de exploración
alpha = 0.1    # tasa de aprendizaje
gamma = 0.9    # factor de descuento
n_episodes = 50

# Inicializar tabla Q con ceros
Q = np.zeros((n_states, len(actions)))
#print("Q: ", Q)

# Entrenamiento
historia_recompensas = []

for episodio in range(n_episodes):
    estado = 0
    total_recompensa = 0
    while estado != n_states - 1:
        accion = elegir_accion(estado)
        nuevo_estado, recompensa = paso(estado, accion)
        # Actualización Q-Learning
        Q[estado, accion] += alpha * (recompensa + gamma * np.max(Q[nuevo_estado]) - Q[estado, accion])
        estado = nuevo_estado
        total_recompensa += recompensa
    historia_recompensas.append(total_recompensa)

# Mostrar tabla Q final
print("Tabla Q final:")
for i in range(n_states):
    print(f"Estado {i}: izquierda={Q[i,0]:.2f}, derecha={Q[i,1]:.2f}")

# Visualizar progreso del aprendizaje
plt.plot(historia_recompensas)
plt.xlabel("Episodio")
plt.ylabel("Recompensa acumulada")
plt.title("Aprendizaje del agente con Q-Learning")
plt.grid(True)
plt.tight_layout()
plt.show()

