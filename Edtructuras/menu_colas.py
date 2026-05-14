# ============================================
# EJERCICIO 6 - MENÚ INTERACTIVO COLAS
# ============================================

from collections import deque

cola = deque()

while True:

    print("\n=== MENÚ COLAS ===")
    print("1. Agregar cliente")
    print("2. Atender cliente")
    print("3. Mostrar cola")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    # Agregar cliente
    if opcion == "1":
        cliente = input("Ingrese el nombre del cliente: ")
        cola.append(cliente)
        print("Cliente agregado correctamente.")

    # Atender cliente
    elif opcion == "2":

        if len(cola) == 0:
            print("No hay clientes en espera.")
        else:
            atendido = cola.popleft()
            print("Atendiendo a:", atendido)

    # Mostrar cola
    elif opcion == "3":

        if len(cola) == 0:
            print("La cola está vacía.")
        else:
            print("\nClientes en espera:")
            for cliente in cola:
                print(cliente)

    # Salir
    elif opcion == "4":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida.")