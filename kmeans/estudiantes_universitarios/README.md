# K-Means Clustering en Estudiantes Universitarios

Este proyecto implementa el algoritmo K-Means para la segmentación de estudiantes universitarios basados en variables como edad, horas de estudio semanales y promedio académico. Utiliza el método del codo para determinar el número óptimo de clusters y visualiza los resultados.

## Descripción

El notebook entrena un modelo de K-Means en un conjunto de datos sintético de 50 estudiantes. Incluye las siguientes funcionalidades:

- Carga y preprocesamiento de datos
- Escalado de variables con StandardScaler
- Determinación del número óptimo de clusters mediante el método del codo
- Entrenamiento del modelo K-Means con 4 clusters
- Visualización de la segmentación mediante gráficos de dispersión
- Análisis de los clusters obtenidos

## Requisitos

- Python 3.x
- pandas
- scikit-learn
- matplotlib
- numpy

## Instalación

1. Clona o descarga el repositorio.
2. Instala las dependencias:

```bash
pip install pandas scikit-learn matplotlib numpy
```

## Uso

1. Abre el notebook en Jupyter Notebook o JupyterLab:

```bash
jupyter notebook K-Means-Estudiantes-Notebook.ipynb
```

2. Ejecuta las celdas en orden para reproducir el análisis.

El notebook generará:

- Gráfico del método del codo
- Gráfico de segmentación de estudiantes coloreado por cluster
- Asignación de clusters a cada estudiante en el DataFrame

## Estructura del Proyecto

- `K-Means-Estudiantes-Notebook.ipynb`: Notebook principal con el código y análisis.
- `informe_kmeans_estudiantes.html`: Informe detallado en formato HTML con explicaciones, código y visualizaciones.
- `codo_estudiantes.png`: Imagen del gráfico del método del codo.
- `grafico_estudiantes.png`: Imagen del gráfico de segmentación.

## Conjunto de Datos

El proyecto utiliza un conjunto de datos sintético con 50 estudiantes, cada uno con tres variables:

- `edad`: Edad del estudiante (21-60 años)
- `horas_estudio`: Horas de estudio semanales (2-15 horas)
- `promedio_academico`: Promedio académico (1.0-9.11)

## Método del Codo

Se evalúa la inercia para K de 1 a 10 clusters. El análisis sugiere un número óptimo entre 2 y 4 clusters, optando por K=4 según la consigna del trabajo práctico.

## Autor

- **Lucas Nahuel Oviedo, Ariel Colato, Coral Tolazzi, Nicolas Mesquiatti, Cristián Monzón y Marco Medina** - Desarrollo inicial

## Licencia

Este proyecto está bajo la Licencia MIT.

## Materia

Este proyecto forma parte del curso de Aprendizaje Automático, Tecnicatura en Ciencia de Datos e Inteligencia Artificial, INSTITUTO SUPERIOR DE FORMACIÓN TÉCNICA N° 197.

## Docente

- Scudero, Yanina Ximena
