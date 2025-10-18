# K-Means Jurisdicciones

Este proyecto contiene un notebook de Jupyter que implementa el algoritmo K-Means para la segmentación de jurisdicciones argentinas basada en el número de viviendas. Utiliza el método del codo para determinar el número óptimo de clusters y visualiza los resultados.

## Descripción

El notebook entrena un modelo de K-Means en un conjunto de datos que incluye las 24 jurisdicciones argentinas (23 provincias y la Ciudad Autónoma de Buenos Aires) con sus respectivos números de viviendas. Incluye las siguientes funcionalidades:

- Carga de bibliotecas necesarias (matplotlib, scikit-learn, pandas, numpy)
- Preprocesamiento de datos con escalado estándar
- Aplicación del método del codo para determinar K óptimo
- Entrenamiento del modelo K-Means con 3 clusters
- Visualización de los resultados mediante gráficos de dispersión
- Análisis de conclusiones basado en los clusters obtenidos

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

1. Abre el notebook `K-Means-Jurisdicciones-Notebook.ipynb` en Jupyter Notebook o JupyterLab.
2. Ejecuta las celdas en orden para cargar datos, procesarlos, entrenar el modelo y visualizar los resultados.
3. El notebook generará gráficos interactivos y mostrará los clusters asignados a cada jurisdicción.

## Estructura del Notebook

- **Cargar las bibliotecas necesarias**: Importación de módulos requeridos.
- **Datos Sin Procesar**: Definición del conjunto de datos con jurisdicciones y número de viviendas.
- **Crear el Data Frame**: Conversión a DataFrame de pandas y escalado de datos.
- **Método CODO**: Determinación del número óptimo de clusters mediante el método del codo.
- **Entrenamiento del modelo K-Means con 3 clusters**: Aplicación del algoritmo con K=3.
- **Creación del gráfico para ver los resultados**: Visualización de la segmentación.
- **Conclusiones**: Análisis de los resultados obtenidos.

## Conjunto de Datos

El conjunto de datos utilizado es un arreglo de diccionarios con 24 entradas, cada una conteniendo:
- `jurisdicción`: Nombre de la provincia o ciudad autónoma.
- `viviendas`: Número total de viviendas en esa jurisdicción.

Los datos están hardcodeados en el notebook y representan estadísticas de viviendas en Argentina.

## Conclusiones

El análisis identifica 3 clusters principales basados en el número de viviendas:
- Cluster 0: Jurisdicciones con menor cantidad de viviendas.
- Cluster 1: Jurisdicciones con cantidad intermedia.
- Cluster 2: Jurisdicciones con mayor cantidad de viviendas (como Buenos Aires y Córdoba).

El método del codo sugiere que K=3 es un valor óptimo para la segmentación.

## Contribuciones

Si deseas contribuir, por favor abre un issue o envía un pull request.

## Licencia

Este proyecto está bajo la Licencia MIT.

## Autor

- **Lucas Nahuel Oviedo, Ariel Colato, Coral Tolazzi, Nicolas Mesquiatti, Cristián Monzón y Marco Medina** - Desarrollo inicial

## Materia

Este proyecto forma parte del curso de Aprendizaje Automático, Tecnicatura en Ciencia de Datos e Inteligencia Artificial, INSTITUTO SUPERIOR DE FORMACIÓN TÉCNICA N° 197.

## Docente

- Scudero, Yanina Ximena