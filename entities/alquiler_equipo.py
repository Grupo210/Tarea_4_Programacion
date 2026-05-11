from entities.servicio import Servicio
from exceptions.servicio_no_disponible import ServicioNoDisponibleException

class AlquilerEquipo(Servicio):
    """Servicio para alquilar equipos"""
    
    def __init__(self, nombre, precio_base, tipo_equipo):
        super().__init__(nombre, precio_base)
        self.tipo_equipo = tipo_equipo
    
    def calcular_costo(self, dias=1):
        """Calcula el costo según los días de alquiler"""
        if dias <= 0:
            raise ServicioNoDisponibleException("Los días deben ser mayor a 0")
        
        return round(self.precio_base * dias, 2)
    
    def describir_servicio(self):
        return f"Alquiler de Equipo: {self.nombre} ({self.tipo_equipo})"