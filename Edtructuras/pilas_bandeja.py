# ============================================
# EJERCICIO 2 - PILA DE BANDEJAS
# ============================================

pila_bandejas = []

print("=== PILA DE BANDEJAS ===")

# Agregar 5 bandejas
for i in range(5):
    color = input(f"Ingrese el color de la bandeja #{i+1}: ")
    pila_bandejas.append(color)

# Mostrar pila
print("\nPila actual:")
print(pila_bandejas)

# Retirar 2 bandejas
retirada1 = pila_bandejas.pop()
print("\nSe retiró:", retirada1)

retirada2 = pila_bandejas.pop()
print("Se retiró:", retirada2)

# Mostrar pila final
print("\nPila final:")
print(pila_bandejas)