# Prueba directa - más segura
print("=== Prueba Cliente (Persona 1) ===")

from entities.entidad import Entidad
from entities.cliente import Cliente

print("Importaciones directas OK")

cliente = Cliente("1012345678", "Juan Diego Gómez", "juandiego@unad.edu.co", "3105551234")
print("✅ ¡Éxito!")
print(cliente)
print(f"Cédula: {cliente.cedula}")