# Detección de Grooming con Clasificador Naive Bayes

## Descripción

Este proyecto implementa un clasificador de Naive Bayes para la detección de grooming en mensajes de texto. El grooming se refiere a comportamientos manipuladores en línea dirigidos a menores. El modelo utiliza el algoritmo Multinomial Naive Bayes para clasificar mensajes como "grooming" o "no grooming" basándose en el contenido textual.

El proyecto incluye:
- Preprocesamiento de texto con CountVectorizer
- Entrenamiento del modelo con validación cruzada estratificada
- Evaluación del rendimiento con métricas de clasificación y matriz de confusión
- Predicción en nuevos mensajes

## Dataset

El dataset utilizado es un conjunto de ejemplo con 20 mensajes etiquetados manualmente:
- 10 mensajes clasificados como "grooming"
- 10 mensajes clasificados como "no grooming"

Los mensajes incluyen frases comunes en conversaciones en línea que pueden indicar intentos de grooming o interacciones inocentes.

## Requisitos

- Python 3.7+
- scikit-learn
- pandas
- numpy
- matplotlib
- seaborn

## Instalación

1. Clona este repositorio:
   ```bash
   git clone https://github.com/tu-usuario/grooming-naive-bayes.git
   cd grooming-naive-bayes
   ```

2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

   O instala manualmente:
   ```bash
   pip install scikit-learn pandas numpy matplotlib seaborn
   ```

## Uso

1. Abre el notebook `grooming_naive_bayes.ipynb` en Jupyter Notebook o JupyterLab.

2. Ejecuta las celdas en orden para:
   - Cargar y explorar los datos
   - Entrenar el modelo con validación cruzada
   - Evaluar el rendimiento
   - Generar la matriz de confusión
   - Realizar predicciones en nuevos mensajes

## Resultados

### Validación Cruzada
- Precisión en cada fold: [1.0, 0.5, 1.0, 0.75, 0.75]
- Precisión media: 0.8
- Desviación estándar: 0.187

### Evaluación en Conjunto de Prueba
- Precisión: 0.86
- Reporte de clasificación:
  ```
                precision    recall  f1-score   support

      grooming       0.67      1.00      0.80         2
   no grooming       1.00      0.80      0.89         5

      accuracy                           0.86         7
     macro avg       0.83      0.90      0.84         7
  weighted avg       0.90      0.86      0.86         7
  ```

### Matriz de Confusión
La matriz de confusión se guarda como `confusion_matrix.png` y muestra el rendimiento del modelo en el conjunto de prueba.

### Predicciones en Nuevos Mensajes
El modelo puede clasificar nuevos mensajes, por ejemplo:
- "¿Podés mandarme una foto tuya? No se la muestres a nadie." → grooming
- "¿Jugamos Minecraft esta tarde?" → no grooming

## Estructura del Proyecto

```
Clasificador Bayesiano Grupal/
├── grooming_naive_bayes.ipynb          # Notebook principal
├── naive_bayes_grupal.py               # Código Python adicional
├── informe_grooming_naive_bayes.html   # Reporte HTML
├── confusion_matrix.png                # Matriz de confusión
├── grooming_classifier_report.md       # Reporte adicional
├── grooming_naive_bayes_improved.ipynb # Versión mejorada
└── README.md                           # Este archivo
```

## Contribución

Si deseas contribuir:
1. Haz un fork del repositorio
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Agrega nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT.

## Materia

Este proyecto forma parte del curso de Aprendizaje Automático, Tecnicatura en Ciencia de Datos e Inteligencia Artificial, INSTITUTO SUPERIOR DE FORMACIÓN TÉCNICA N° 197.

## Docente

- Scudero, Yanina Ximena