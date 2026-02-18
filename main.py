from parte1 import operaciones_O1, probar_binaria
from parte2 import probar_lineal, probar_insercion
from parte3 import comparar_tiempos, comparar_memoria, graficas

def menu():
    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Operaciones O(1)")
        print("2. Búsqueda binaria O(log n)")
        print("3. Búsqueda lineal")
        print("4. Inserción ordenada")
        print("5. Comparar tiempos")
        print("6. Comparar memoria")
        print("7. Gráficas")
        print("8. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1": operaciones_O1()
        elif opcion == "2": probar_binaria()
        elif opcion == "3": probar_lineal()
        elif opcion == "4": probar_insercion()
        elif opcion == "5": comparar_tiempos()
        elif opcion == "6": comparar_memoria()
        elif opcion == "7": graficas()
        elif opcion == "8": break
        else: print("Opción inválida.")

if __name__ == "__main__":
    menu()
