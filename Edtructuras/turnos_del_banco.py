# ============================================
# EJERCICIO 3 - TURNOS DEL BANCO
# ============================================

from collections import deque

cola = deque()

print("=== TURNOS DEL BANCO ===")

# Agregar 4 clientes
for i in range(4):
    cliente = input(f"Ingrese el nombre del cliente #{i+1}: ")
    cola.append(cliente)

# Mostrar fila
print("\nFila actual:")
for persona in cola:
    print(persona)

# Atender 2 clientes
atendido1 = cola.popleft()
print("\nAtendiendo:", atendido1)

atendido2 = cola.popleft()
print("Atendiendo:", atendido2)

# Mostrar siguiente cliente
print("\nSiguiente cliente:")
print(cola[0])