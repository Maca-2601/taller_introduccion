def operaciones_O1():
    print("\n=== Operaciones O(1) ===")

    # Par o impar
    print("\nPrimero vamos a verificar si un número es par o impar.")
    n = int(input("Por favor digite un número entero: "))
    # O(1): el cálculo n % 2 siempre toma tiempo constante.
    if n % 2 == 0:
        print(f"El número que ingresaste es {n} y es PAR.")
    else:
        print(f"El número que ingresaste es {n} y es IMPAR.")

    # Último dígito
    print("\nAhora vamos a obtener el último dígito de ese número.")
    ultimo = n % 10
    # O(1): el cálculo n % 10 también es constante.
    print(f"El número completo que ingresaste es {n} y su último dígito es: {ultimo}")

    # Mayor entre dos números
    print("\nFinalmente, vamos a comparar dos números para saber cuál es mayor.")
    a = int(input("Ingrese el primer número (a): "))
    b = int(input("Ingrese el segundo número (b): "))
    # O(1): la comparación a > b se hace en tiempo constante.
    mayor = a if a > b else b
    print(f"Entre los números {a} y {b}, el mayor es: {mayor}")


def busqueda_binaria(lista, objetivo):
    izq, der = 0, len(lista) - 1
    comps = 0
    while izq <= der:
        medio = (izq + der) // 2
        comps += 1
        if lista[medio] == objetivo:
            return medio, comps
        elif lista[medio] < objetivo:
            izq = medio + 1
        else:
            der = medio - 1
    return -1, comps


def probar_binaria():
    for n in [100, 1000, 10000]:
        lista = list(range(1, n+1))
        print(f"\n=== Prueba con n = {n} ===")
        _, c1 = busqueda_binaria(lista, lista[len(lista)//2])
        print("Mejor caso (elemento en el centro):", c1, "comparaciones → O(1)")
        _, c2 = busqueda_binaria(lista, -1)
        print("Peor caso (elemento no está):", c2, "comparaciones → O(log n)")
        _, c3 = busqueda_binaria(lista, lista[0])
        print("Peor caso (elemento en un extremo):", c3, "comparaciones → O(log n)")
