# Representar cartas con tuplas y verificar si hay un poker

def poker(cartas):
    numeros = [c[0] for c in cartas]  # saco solo los números
    for n in numeros:
        if numeros.count(n) == 4:  # si un número aparece 4 veces
            return True
    return False

# Ejemplo
cartas = [(10, "corazones"), (10, "tréboles"), (10, "picas"), (10, "diamantes"), (7, "corazones")]
print("¿Hay poker?:", poker(cartas))


#  Producto escalar entre dos vectores

def producto_escalar(v1, v2):
    if len(v1) != len(v2):
        print("Los vectores deben tener el mismo tamaño.")
        return None
    total = 0
    for i in range(len(v1)):
        total += v1[i] * v2[i]
    return total

# Ejemplo
print("Producto escalar:", producto_escalar([1, 2, 3], [4, 5, 6]))