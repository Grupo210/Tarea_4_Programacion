from entities.cliente import Cliente
from entities.reserva_sala import ReservaSala
from entities.alquiler_equipo import AlquilerEquipo
from entities.asesoria_especializada import AsesoriaEspecializada
from entities.reserva import Reserva
from utils.logger import logger

print("=== SISTEMA DE GESTIÓN DE RESERVAS - SOFTWARE FJ ===\n")

def main():
    try:
        # Cliente
        cliente1 = Cliente("1012345678", "Juan Diego Gómez", "juandiego@unad.edu.co", "3105551234")
        print("✅ Cliente:", cliente1)

        # Servicios
        sala = ReservaSala("Sala de Reuniones A", 80000, 10)
        print("✅ Servicio:", sala)

        # Reserva
        reserva1 = Reserva(cliente1, sala, 3)
        print("✅ Reserva creada:", reserva1)
        
        reserva1.confirmar()
        
        costo = reserva1.calcular_costo()
        print(f"💰 Costo total de la reserva: ${costo:,}")

        print("\n🎉 ¡El sistema está funcionando!")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()