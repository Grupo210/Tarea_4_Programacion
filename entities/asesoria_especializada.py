from entities.servicio import Servicio
from exceptions.servicio_no_disponible import ServicioNoDisponibleException

class AsesoriaEspecializada(Servicio):
    """Servicio de asesoría especializada"""
    
    def __init__(self, nombre, precio_base, duracion_horas):
        super().__init__(nombre, precio_base)
        self.duracion_horas = duracion_horas
    
    def calcular_costo(self, horas_extra=0):
        """Costo base + horas adicionales"""
        if horas_extra < 0:
            raise ServicioNoDisponibleException("Las horas extra no pueden ser negativas")
        
        costo_total = self.precio_base + (horas_extra * 50000)
        return round(costo_total, 2)
    
    def describir_servicio(self):
        return f"Asesoría Especializada: {self.nombre} ({self.duracion_horas} horas base)"