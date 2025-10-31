# Ejercicio 5: Calcular la norma de un vector

import math

def norma(v):
    suma = 0
    for i in v:
        suma += i**2
    return math.sqrt(suma)

# Ejemplo
print("Norma del vector:", norma([3, 4]))