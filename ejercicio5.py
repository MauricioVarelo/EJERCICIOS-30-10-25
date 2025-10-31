# Ejercicio 6: Clasificar números según un valor k

def clasificar(lista, k):
    menores = []
    iguales = []
    mayores = []
    multiplos = []

    for n in lista:
        if n < k:
            menores.append(n)
        elif n == k:
            iguales.append(n)
        else:
            mayores.append(n)
        
        if n % k == 0:
            multiplos.append(n)
    
    return menores, iguales, mayores, multiplos

# Ejemplo
nums = [2, 5, 8, 10, 3, 15, 20]
k = 5
men, ig, may, mult = clasificar(nums, k)

print(f"Menores que {k}: {men}")
print(f"Iguales a {k}: {ig}")
print(f"Mayores que {k}: {may}")
print(f"Múltiplos de {k}: {mult}")