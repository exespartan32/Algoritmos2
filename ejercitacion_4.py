from algo1 import *
from linkedlist import *
from random import *

def organizar_mitad_menores(A):
    if not A:
        return A
    n = len(A)

    # 1. Definir la posición central y el pivote
    indice_mitad = (n - 1) // 2 
    pivot = A[indice_mitad]

    menores = []
    mayores = []

    # 2. Clasificar los elementos (omitiendo el pivote central)
    for i in range(n):
        if i == indice_mitad:
            continue
        if A[i] < pivot:
            menores.append(A[i])
        else:
            mayores.append(A[i])

    # 3. Calcular la distribución exacta
    mitad_menores = len(menores) // 2

    # El lado izquierdo debe tener tamaño igual a 'mid_idx'
    # Rellenamos el espacio sobrante con elementos mayores
    necesarios_izquierda = indice_mitad - mitad_menores

    # 4. Ensamblar las listas resultantes
    izq = menores[:mitad_menores] + mayores[:necesarios_izquierda]
    der = menores[mitad_menores:] + mayores[necesarios_izquierda:]

    return izq + [pivot] + der

lista_original = [7,8,3,2,5,4,1,6,10,9]
print(organizar_mitad_menores(lista_original))

