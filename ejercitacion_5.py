from algo1 import *
from linkedlist import *


def Contiene_Suma(A, n):
    longitud = len(A)
    # Tomamos un número a la vez
    for i in range(longitud):
        # Lo sumamos con cada uno de los números restantes hacia adelante
        for j in range(i + 1, longitud):
            if A[i] + A[j] == n:
                return True
    return False


