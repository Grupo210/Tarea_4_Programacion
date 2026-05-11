from abc import ABC, abstractmethod
from entities.entidad import Entidad
from exceptions.servicio_no_disponible import ServicioNoDisponibleException

class Servicio(Entidad):
    """Clase abstracta para los servicios que ofrece la empresa"""
    def __init__(self, nombre, precio_base):
        super().__init__()
        self.nombre = nombre
        self.precio_base = precio_base
        self.validar()
    
    def calcular_costo(self, **kwargs):
        """Este método lo vamos a implementar diferente en cada tipo de servicio"""
        pass
    
    def describir_servicio(self):
        """Devuelve una descripción del servicio"""
        pass
    
    def validar(self):
        if self.precio_base <= 0:
            raise ServicioNoDisponibleException("El precio base debe ser mayor que cero")
    
    def __str__(self):
        return f"Servicio: {self.nombre} - Precio base: ${self.precio_base}"