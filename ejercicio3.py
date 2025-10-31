# Ejercicio 4: Verificar si dos vectores son paralelos

def son_paralelos(v1, v2):
    if len(v1) != len(v2):
        print("Los vectores deben tener la misma longitud.")
        return False
    
    try:
        razon = v1[0] / v2[0]
        for i in range(1, len(v1)):
            if v2[i] == 0 or v1[i] / v2[i] != razon:
                return False
        return True
    except ZeroDivisionError:
        return False

# Ejemplo
print("¿Son paralelos?:", son_paralelos([2, 4, 6], [1, 2, 3]))