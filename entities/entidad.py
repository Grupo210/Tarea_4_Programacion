from abc import ABC, abstractmethod
import datetime
class Entidad(ABC):
    """
    Clase abstracta base para todas las entidades del sistema.
    Demuestra el principio de ABSTRACCIÓN.
    """
    def __init__(self):
        self.fecha_creacion = datetime.datetime.now()
    @abstractmethod
    def validar(self):
        """Método abstracto que deben implementar todas las subclases."""
        pass
    def __str__(self):
        return f"{self.__class__.__name__} - Creado: {self.fecha_creacion.strftime('%Y-%m-%d %H:%M:%S')}"