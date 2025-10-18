# Clasificador Bayesiano Naive Bayes

Este proyecto implementa un clasificador de Naive Bayes para la clasificación de texto, específicamente para distinguir entre noticias reales y falsas. Utiliza validación cruzada para una evaluación más robusta del modelo.

## Descripción

El código entrena un modelo de Naive Bayes Multinomial en un conjunto de datos de noticias etiquetadas como "real" o "fake". Incluye las siguientes funcionalidades:

- Preprocesamiento de texto con CountVectorizer
- Entrenamiento del modelo
- Evaluación mediante validación cruzada (5 folds estratificados)
- Reporte de métricas de clasificación
- Matriz de confusión
- Predicción en nuevas noticias

## Requisitos

- Python 3.x
- pandas
- scikit-learn
- seaborn
- matplotlib
- numpy

## Instalación

1. Clona o descarga el repositorio.
2. Instala las dependencias:

```bash
pip install pandas scikit-learn seaborn matplotlib numpy
```

## Uso

Ejecuta el script principal:

```bash
python naive_bayes_individual.py
```

El script imprimirá:
- El conjunto de datos
- Resultados de la validación cruzada (precisión por fold, media y desviación estándar)
- Reporte de clasificación en un conjunto de prueba
- Matriz de confusión (mostrada en una gráfica)
- Predicciones para nuevas noticias de ejemplo

## Estructura del Código

- `naive_bayes_individual.py`: Script principal que contiene todo el código del clasificador.
- `bayesiano.ipynb`: Jupyter Notebook del código del clasificador.
- `informe_naive_bayes.html`: informe del trabajo en formato html.
- `informe_naive_bayes_oviedo.pdf`: versión en PDF del informe en formato html.


## Conjunto de Datos

El código utiliza un conjunto de datos pequeño de ejemplo con 10 noticias etiquetadas. En un entorno de producción, se recomienda usar un conjunto de datos más grande y diverso.

## Validación Cruzada

Se utiliza StratifiedKFold con 5 folds para asegurar una distribución balanceada de las clases en cada fold, proporcionando una evaluación más confiable del rendimiento del modelo.

## Contribuciones

Si deseas contribuir, por favor abre un issue o envía un pull request.

## Licencia

Este proyecto está bajo la Licencia MIT.

## Autor

- **Lucas Nahuel Oviedo** - Desarrollo inicial

## Materia

Este proyecto forma parte del curso de Aprendizaje Automático, Tecnicatura en Ciencia de Datos e Inteligencia Artificial, INSTITUTO SUPERIOR DE FORMACIÓN TÉCNICA N° 197.

## Docente

- Scudero, Yanina Ximena

## Declaración de uso de IA
Este trabajo fue desarrollado con el apoyo de herramientas de inteligencia artificial, utilizadas para asistencia en redacción técnica, generación y corrección de código y revisión estructural. El autor se encargó de supervisar, editar y validar cada parte del contenido generado, asegurando su calidad y pertinencia.