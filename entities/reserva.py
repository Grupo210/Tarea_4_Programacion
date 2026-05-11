from entities.entidad import Entidad
from exceptions.reserva_invalida import ReservaInvalidaException

class Reserva(Entidad):
    """Clase que representa una reserva"""
    
    def __init__(self, cliente, servicio, duracion):
        super().__init__()
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"
        self.validar()
    
    def validar(self):
        if not self.cliente:
            raise ReservaInvalidaException("La reserva debe tener un cliente")
        if not self.servicio:
            raise ReservaInvalidaException("La reserva debe tener un servicio")
        if self.duracion <= 0:
            raise ReservaInvalidaException("La duración debe ser mayor a 0")
    
    def confirmar(self):
        self.estado = "Confirmada"
        print(f"✅ Reserva confirmada para {self.cliente.nombre}")
    
    def cancelar(self):
        self.estado = "Cancelada"
        print(f"❌ Reserva cancelada para {self.cliente.nombre}")
    
    def calcular_costo(self):
        """Calcula el costo usando polimorfismo"""
        try:
            # Para ReservaSala usamos 'horas'
            if "ReservaSala" in self.servicio.__class__.__name__:
                return self.servicio.calcular_costo(horas=self.duracion)
            # Para los otros servicios
            else:
                return self.servicio.calcular_costo()
        except:
            # Si falla, intentamos sin parámetros
            return self.servicio.calcular_costo()
    
    def __str__(self):
        return f"Reserva → Cliente: {self.cliente.nombre} | Servicio: {self.servicio.nombre} | Duración: {self.duracion} | Estado: {self.estado}"