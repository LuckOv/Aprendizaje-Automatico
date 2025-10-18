import pandas as pd

data = {
    'text': ["El presidente anunció una nueva reforma educativa ", "Descubren que la vacuna convierte a las personas en robots", "La NASA confirma el hallazgo de agua en Marte", "Científicos afirman que la Tierra es plana", "El ministerio de salud lanza campaña contra el dengue", "Celebridades usan crema milagrosa para rejuvenecer 30 años", "Se inaugura el nuevo hospital en la ciudad", "Estudio revela que comer chocolate cura el cáncer", "Gobierno aprueba ley de protección ambiental", "Investigadores aseguran que los teléfonos espían nuestros sueños"],
    'label': ["real","fake","real","fake","real","fake","real","fake","real","fake"]
}

df = pd.DataFrame(data)
X = df['text']
y = df['label']
print(df)

# 2 Validación cruzada
from sklearn.model_selection import cross_val_score, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Crear pipeline con vectorizador y modelo
pipeline = Pipeline([
    ('vectorizer', CountVectorizer()),
    ('classifier', MultinomialNB())
])

# Validación cruzada con 5 folds estratificados
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_val_score(pipeline, X, y, cv=cv, scoring='accuracy')
print("Precisión en cada fold:", scores)
print("Precisión media:", scores.mean())
print("Desviación estándar:", scores.std())

# Entrenar el modelo en todo el conjunto de datos para predicciones futuras
pipeline.fit(X, y)
model = pipeline.named_steps['classifier']
vectorizer = pipeline.named_steps['vectorizer']

# Para visualización de matriz de confusión, usar un split simple
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.33, random_state=42)
pipeline_split = Pipeline([
    ('vectorizer', CountVectorizer()),
    ('classifier', MultinomialNB())
])
pipeline_split.fit(X_train, y_train)
y_pred = pipeline_split.predict(X_test)
print("Reporte de clasificación en conjunto de prueba:\n", classification_report(y_test, y_pred))
print("Precisión en conjunto de prueba:", accuracy_score(y_test, y_pred))

# Confusion matrix
cm = confusion_matrix(y_test, y_pred, labels=pipeline_split.named_steps['classifier'].classes_)
sns.heatmap(cm, annot=True, fmt='d', xticklabels=pipeline_split.named_steps['classifier'].classes_, yticklabels=pipeline_split.named_steps['classifier'].classes_)
plt.xlabel('Predicted')
plt.ylabel('True')
plt.savefig('confusion_matrix.png')
plt.show()

# 5 Clasificación de nuevas noticias
nuevas_noticias = [
    "Nuevo estudio demuestra que el café mejora la memoria",
    "Expertos afirman que los gatos pueden hablar con humanos",
]
nuevas_noticias_vectorized = vectorizer.transform(nuevas_noticias)
predicciones = model.predict(nuevas_noticias_vectorized)
print("Predicciones para nuevas noticias:", list(zip(nuevas_noticias, predicciones)))# Separar características y etiquetas

