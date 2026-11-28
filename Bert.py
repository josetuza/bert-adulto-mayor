import csv #Lee archivo csv
from unidecode import unidecode # Quita los caracteres especiales del texto
from sentence_transformers import SentenceTransformer #Inicializa un modelo preentrenado para generar representaciones semánticas de frases y documentos enteros
from scipy.spatial.distance import cosine #Mide la similitud semántica entre vectores de embeddings de texto.

# Carga el modelo BERT preentrenado una sola vez (antes se cargaba en cada comparación)
model = SentenceTransformer('bert-base-nli-mean-tokens')

#Función que calcula la similitud
def calculate_similarity(sentence1, sentence2):
    # Calcula los embeddings de las oraciones, toma como entrada un texto o una lista de textos y devuelve los embeddings correspondientes.
    embeddings = model.encode([sentence1, sentence2])
    
    # Calcula la similitud de coseno entre los embeddings, representaciones numéricas de palabras, 
    # frases o documentos que capturan información semántica y sintáctica.
    similarity = 1 - cosine(embeddings[0], embeddings[1])
    
    # Retorna el  peso de la similitud
    return similarity

# bucle que permite ingresar varias veces las expreciones asta ingresar la palabra no.
verifica=True
while True:
    # Pide las expreciones
    expresion= input("Ingrese la expresión: ")
    if expresion.lower() == "no":
        break
    peso=0.0
    defin=""
    print("\n\nProceso de calculo de pesos\nPeso\t\t\t\tDefinición\n")
    # Abre el archivo CSV en el modo lectura
    with open('Definiciones.csv', 'r', encoding='utf-8') as archivo_csv:
        # leer el archivo
        lector_csv = csv.DictReader(archivo_csv)

        # Lee la columna indicada
        columna_deseada = 'Definicion'
        columnaId='Id'

        # Lee las filas de la columna establecida
        for fila in lector_csv:
            valor = fila[columna_deseada]
            id = fila[columnaId]
            expre = unidecode(expresion)
            palabra = unidecode(id)
            #print(expre)
            #print(palabra)
            if palabra in expre:
                pesoSimiliud = calculate_similarity(expresion, valor)
                print(pesoSimiliud,"\t",valor)
                if pesoSimiliud>peso:
                    peso=pesoSimiliud
                    defin=valor
    # Muestra el resultado
    print("\n\nResultado:\n\nPeso\t\t\t\tDefinición\n",peso,"\t",defin,"\n\n")