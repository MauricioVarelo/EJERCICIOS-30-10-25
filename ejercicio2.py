# Ejercicio 3: Verificar si dos vectores son ortogonales

def producto_escalar(v1, v2):
    total = 0
    for i in range(len(v1)):
        total += v1[i] * v2[i]
    return total

def son_ortogonales(v1, v2):
    res = producto_escalar(v1, v2)
    if res == 0:
        return True
    else:
        return False

# Ejemplo
print("¿Son ortogonales?:", son_ortogonales([1, 2], [-2, 1]))