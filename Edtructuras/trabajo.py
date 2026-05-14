# ============================================
# EJERCICIO 1 - HISTORIAL DEL NAVEGADOR
# ============================================

# Crear pila vacía
historial = []

print("=== HISTORIAL DEL NAVEGADOR ===")

# Agregar 4 páginas web
for i in range(4):
    pagina = input(f"Ingrese la página web #{i+1}: ")
    historial.append(pagina)

# Mostrar historial completo
print("\nHistorial completo:")
print(historial)

# Eliminar las últimas 2 páginas
cerrada1 = historial.pop()
print("\nSe cerró:", cerrada1)

cerrada2 = historial.pop()
print("Se cerró:", cerrada2)

# Mostrar página actual
print("\nPágina actual:")
print(historial[-1])