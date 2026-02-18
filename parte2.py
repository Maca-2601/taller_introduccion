def busqueda_lineal(lista, objetivo):
    comps = 0
    for i, valor in enumerate(lista):
        comps += 1 #cada comparación es O(1)
        if valor == objetivo:
            return i, comps
    return -1, comps


def probar_lineal():
    lista = list(range(1, 11)) # [1,2,3,...,10]

    print("\n=== Búsqueda lineal ===")

    # Mejor caso: valor en la primera posición
    _, c1 = busqueda_lineal(lista, lista[0])
    print(f"Mejor caso: valor {lista[0]} en la primera posición → {c1} comparaciones → Complejidad O(1)")

    # Caso promedio: valor en la mitad 
    _, c2 = busqueda_lineal(lista, lista[len(lista)//2]) 
    print(f"Caso promedio: valor {lista[len(lista)//2]} en la mitad → {c2} comparaciones → Complejidad O(n)")

    # Peor caso: valor no está en la lista
    _, c3 = busqueda_lineal(lista, -1)
    print(f"Peor caso: valor -1 no está en la lista → {c3} comparaciones → Complejidad O(n)")




def insertar_ordenado(lista, valor):
    i = 0
    while i < len(lista) and lista[i] < valor:
        i += 1
    lista.insert(i, valor)
    return lista


def probar_insercion():
    lista = [10, 20, 30, 40, 50]

    print("\n=== Inserción ordenada ===")
    print("Lista original:", lista)

    # Mejor caso: insertar al final
    valor_final = 60
    nueva = insertar_ordenado(lista.copy(), valor_final)
    print(f"\nMejor caso: insertar {valor_final} al final")
    print("Resultado:", nueva)
    print("Complejidad: O(1) → no hay desplazamientos.")

    # Peor caso: insertar al inicio
    valor_inicio = 5
    nueva = insertar_ordenado(lista.copy(), valor_inicio)
    print(f"\nPeor caso: insertar {valor_inicio} al inicio")
    print("Resultado:", nueva)
    print("Complejidad: O(n) → se desplazan todos los elementos.")
