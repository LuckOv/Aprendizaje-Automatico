# Implementación del Algoritmo FOIL

Este repositorio contiene una implementación simplificada del algoritmo FOIL (First Order Inductive Learner) en Python, como ejercicio práctico para la materia **Aprendizaje Automático**.

## ¿Qué es FOIL?

FOIL es un algoritmo de aprendizaje automático utilizado para la inducción de reglas lógicas a partir de ejemplos positivos y negativos. Se enfoca en encontrar atributos que distinguen claramente los casos positivos de los negativos, generando reglas del tipo "SI condición ENTONCES clase".

La **Ganancia FOIL** es una métrica utilizada para evaluar qué tan buena es una condición candidata para agregar a una regla, calculada como:

```
FOIL Gain = p * (log₂(p/(p+n)) - log₂(P/(P+N)))
```

Donde:
- `P`: Número total de ejemplos positivos
- `N`: Número total de ejemplos negativos
- `p`: Ejemplos positivos que cumplen la condición
- `n`: Ejemplos negativos que cumplen la condición

## Contenido del Código (foil.py)

### 1. Inducción de Reglas Básica
- **Datos**: Conjunto de ejemplo con personas y atributos (edad, ocupación, educación, alumno)
- **Algoritmo**: Implementación simplificada que encuentra valores de atributos presentes solo en ejemplos positivos
- **Salida**: Regla inducida para identificar alumnos

### 2. Cálculo de Ganancia FOIL
- **Condición**: `ocupacion == "estudiante"`
- **Cálculos**: Muestra paso a paso P, N, p, n y la ganancia FOIL
- **Resultado**: Valor numérico de la ganancia

### 3. Ejercicio 1: Empleados en Formación
- **Datos**: Empleados con atributos (edad, departamento, nivel_educativo, en_formacion)
- **Objetivo**: Inducir reglas para identificar empleados en formación
- **Análisis**: Comentarios sobre qué atributos son discriminantes

### 4. Ejercicios de Ganancia FOIL
- **Ejercicio con nivel_educativo**: Calcula ganancia para `nivel_educativo == "terciario"`
- **Ejercicio con edad**: Calcula ganancia para `edad <= 23`

## Funciones Implementadas

### `inducir_regla(positivos, negativos)`
Induce una regla simple basada en atributos que distinguen ejemplos positivos de negativos.

### `log2_safe(x)`
Calcula el logaritmo en base 2 de manera segura, retornando -∞ para valores ≤ 0.

## Cómo Ejecutar

```bash
python foil.py
```

El código imprimirá en consola:
- La regla inducida para identificar alumnos
- Los cálculos de ganancia FOIL con sus valores intermedios
- Las reglas y ganancias para los ejercicios

## Resultados Esperados

### Regla Inducida
```
Regla inducida para identificar a un alumno:
- ocupacion debe ser uno de: ['estudiante']
- educacion debe ser uno de: ['secundaria', 'terciario']
```

### Ganancia FOIL
```
P = 5, N = 3
p = 4, n = 0
p / (p + n) = 1.000
P / (P + N) = 0.625
log2(p / (p + n)) = 0.000
log2(P / (P + N)) = -0.678
FOIL Gain = 2.710
```

## Conceptos Practicados

- Inducción de reglas lógicas
- Cálculo de métricas de ganancia en aprendizaje automático
- Manejo de datos categóricos y numéricos
- Aplicación de algoritmos de aprendizaje simbólico
- Análisis de atributos discriminantes

## Archivos Relacionados

- `foil.py`: Implementación principal
- `foil.ipynb`: Versión en Jupyter Notebook
- `informe.html`: Informe desarrollado en html
- `AlgoritmoFOIL_OviedoLucas.pdf`: versión den PDF del inforome.html

## Licencia

Este proyecto está bajo la Licencia MIT.

## Autor

- **Lucas Nahuel Oviedo** - Desarrollo inicial

## Materia

Este proyecto forma parte del curso de Aprendizaje Automático, Tecnicatura en Ciencia de Datos e Inteligencia Artificial, INSTITUTO SUPERIOR DE FORMACIÓN TÉCNICA N° 197.

## Docente

- Scudero, Yanina Ximena

## Declaración de uso de IA
Este trabajo fue desarrollado con el apoyo de herramientas de inteligencia artificial, utilizadas para asistencia en redacción técnica, generación y correción de código y revisión estructural. El autor se encargó de supervisar, editar y validar cada parte del contenido generado, asegurando su calidad y pertinencia.