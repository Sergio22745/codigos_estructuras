# ============================================
# EJERCICIO 5 - MENÚ INTERACTIVO PILAS
# ============================================

pila = []

while True:

    print("\n=== MENÚ PILAS ===")
    print("1. Agregar elemento")
    print("2. Eliminar elemento")
    print("3. Mostrar pila")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    # Agregar
    if opcion == "1":
        elemento = input("Ingrese el elemento: ")
        pila.append(elemento)
        print("Elemento agregado correctamente.")

    # Eliminar
    elif opcion == "2":

        if len(pila) == 0:
            print("La pila está vacía.")
        else:
            eliminado = pila.pop()
            print("Elemento eliminado:", eliminado)

    # Mostrar
    elif opcion == "3":

        if len(pila) == 0:
            print("La pila está vacía.")
        else:
            print("Pila actual:")
            print(pila)

    # Salir
    elif opcion == "4":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida.")