from entities.servicio import Servicio
from exceptions.servicio_no_disponible import ServicioNoDisponibleException

class ReservaSala(Servicio):
    """Servicio para reservar salas"""
    
    def __init__(self, nombre, precio_base, capacidad):
        super().__init__(nombre, precio_base)
        self.capacidad = capacidad
    
    def calcular_costo(self, horas=1, descuento=0):
        """Calcula el costo según las horas y descuento"""
        if horas <= 0:
            raise ServicioNoDisponibleException("Las horas deben ser mayor a 0")
        
        costo = self.precio_base * horas
        costo_final = costo - (costo * descuento)
        return round(costo_final, 2)
    
    def describir_servicio(self):
        return f"Reserva de Sala: {self.nombre} (Capacidad: {self.capacidad} personas)"
    
    def __str__(self):
        return f"Sala: {self.nombre} | Capacidad: {self.capacidad} | Precio por hora: ${self.precio_base}"