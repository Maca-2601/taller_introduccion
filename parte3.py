import time, tracemalloc, matplotlib.pyplot as plt
from parte1 import busqueda_binaria
from parte2 import busqueda_lineal

def comparar_tiempos():
    print("\n=== Comparación de tiempos: búsqueda lineal vs binaria ===")
    print("n | Lineal (ms) | Binaria (ms)")
    print("-"*40)
    for n in [1000, 10000, 100000]:
        lista = list(range(n))

        # Búsqueda lineal: peor caso (elemento inexistente)
        t0 = time.perf_counter()
        for _ in range(50):
            busqueda_lineal(lista, -1)
        tl = (time.perf_counter() - t0) / 50 * 1000

        # Búsqueda binaria: peor caso (elemento inexistente)
        t0 = time.perf_counter()
        for _ in range(50):
            busqueda_binaria(lista, -1)
        tb = (time.perf_counter() - t0) / 50 * 1000

        print(f"{n} | {tl:.3f} | {tb:.3f}")

    print("\nConclusión: La búsqueda binaria es más eficiente porque O(log n) crece mucho más lento que O(n).")


def comparar_memoria(n=100000):
    print("\n=== Comparación de memoria: lista vs generador ===")
    print(f"Prueba con n = {n}")

    tracemalloc.start()

    # Lista de cuadrados
    lista = [i*i for i in range(n)]
    mem_lista = tracemalloc.get_traced_memory()[1] / 1e6
    tracemalloc.reset_peak()

    # Generador de cuadrados
    gen = (i*i for i in range(n))
    list(gen)  # consumir el generador
    mem_gen = tracemalloc.get_traced_memory()[1] / 1e6

    tracemalloc.stop()

    print(f"Memoria lista MB: {mem_lista:.2f}")
    print(f"Memoria generador MB: {mem_gen:.2f}")
    print("\nConclusión: la lista ocupa O(n) espacio, mientras que el generador usa O(1).")


def graficas():
    print("\n=== Gráficas de búsqueda binaria ===")
    tamaños = [100, 1000, 5000, 10000]
    tiempos, comps = [], []

    for n in tamaños:
        lista = list(range(n))

        # Tiempo de búsqueda binaria (peor caso: elemento inexistente)
        t0 = time.perf_counter()
        busqueda_binaria(lista, -1)
        t = (time.perf_counter() - t0) * 1000
        tiempos.append(t)

        # Comparaciones aproximadas (log2(n))
        comps.append(int(round((len(lista)).bit_length())))

    # Mostrar resultados en consola
    for n, t, c in zip(tamaños, tiempos, comps):
        print(f"n={n}, tiempo={t:.4f} ms, comparaciones={c}")

    # Gráfica de tiempos
    plt.plot(tamaños, tiempos, marker='o')
    plt.title("Tiempo búsqueda binaria")
    plt.xlabel("n")
    plt.ylabel("ms")
    plt.grid(True)
    plt.show()

    # Gráfica de comparaciones
    plt.plot(tamaños, comps, marker='o')
    plt.title("Comparaciones búsqueda binaria")
    plt.xlabel("n")
    plt.ylabel("Comparaciones")
    plt.grid(True)
    plt.show()

    print("\nConclusión: tanto el tiempo como las comparaciones crecen como O(log n).")
