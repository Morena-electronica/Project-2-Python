def lista():
    print("Ingrese 5 números:")

    cantidad = 5
    numeros = []

    for n in range(cantidad):
        n = int(input("Ingrese un número: "))
        numeros.append(n)

    return numeros

def filtrar_pares_impares(numeros):
    pares = []
    impares = []

    for n in numeros:
        if n % 2 == 0:
            pares.append(n)
        else:
            impares.append(n)

    return pares, impares

def mostrar_resultados(numeros, pares, impares):
    print("Números ingresados:", numeros)
    print("Números pares:", pares)
    print("Números impares:", impares)

numeros = lista()
pares, impares = filtrar_pares_impares(numeros)
mostrar_resultados(numeros, pares, impares)