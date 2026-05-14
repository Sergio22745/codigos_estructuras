# ============================================
# EJERCICIO 4 - COLA DE IMPRESIÓN
# ============================================

from collections import deque

impresion = deque()

print("=== COLA DE IMPRESIÓN ===")

# Agregar 5 archivos
for i in range(5):
    archivo = input(f"Ingrese el archivo #{i+1}: ")
    impresion.append(archivo)

# Mostrar cola
print("\nArchivos en cola:")
for archivo in impresion:
    print(archivo)

# Imprimir 3 archivos
for i in range(3):
    impreso = impresion.popleft()
    print("\nImprimiendo:", impreso)

# Mostrar pendientes
print("\nDocumentos pendientes:")
for archivo in impresion:
    print(archivo)