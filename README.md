# Desambiguación semántica de expresiones de adultos mayores con BERT

Script en Python que recibe una expresión (por ejemplo, *"Quiero café en la mañana"*) y determina cuál de
las definiciones posibles de una palabra ambigua se ajusta mejor al contexto, usando **embeddings de BERT**
y **similitud de coseno**.

## ¿Cómo funciona?

1. El usuario escribe una expresión.
2. El programa busca en `Definiciones.csv` las palabras clave (columna `Id`) que aparecen en la expresión.
3. Para cada definición de esa palabra, genera embeddings con el modelo `bert-base-nli-mean-tokens`
   (librería `sentence-transformers`) y calcula la similitud de coseno con la expresión.
4. Muestra el **peso** de cada definición y devuelve la de mayor similitud.

Ejemplo: la palabra *café* puede ser una bebida, un lugar, una planta o un color; *oración* puede ser una
plegaria, una unidad gramatical o una sentencia judicial.

## Tecnologías

Python · sentence-transformers (BERT) · SciPy · Unidecode · CSV

## Instalación y uso

```bash
git clone https://github.com/josetuza/bert-adulto-mayor.git
cd bert-adulto-mayor
python -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
python Bert.py
```

Escribe una expresión y presiona Enter. Para salir, escribe `no`.

## Estructura

```
├── Bert.py               # Script principal
├── Definiciones.csv      # Palabras ambiguas (Id) y sus posibles definiciones
└── requirements.txt
```

## Datos

El dataset original contiene frases dichas por adultos mayores durante su rutina diaria, junto con edad,
género, iniciales y hora (columnas: `Nombre/Iniciales`, `Edad`, `Género`, `Frase`, `Hora`). Por tratarse de
datos de personas (algunas frases mencionan salud y medicación), **no se publica en este repositorio**.

## Posibles mejoras

- Ampliar `Definiciones.csv` con más palabras y significados.
- Evaluar la precisión del método con un conjunto de frases etiquetadas.
- Probar modelos multilingües o en español.

## Autor

José Ricardo Tuza Pacheco · Ingeniero en Ciencias de la Computación · Cuenca, Ecuador
