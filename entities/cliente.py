from entities.entidad import Entidad
from exceptions.datos_invalidos import DatosInvalidosException

class Cliente(Entidad):
    """
    Clase Cliente con encapsulación y validaciones robustas.
    Parte de la Persona 1.
    """
    
    def __init__(self, cedula: str, nombre: str, email: str, telefono: str):
        super().__init__()
        self.__cedula = cedula.strip()
        self.nombre = nombre.strip()
        self.email = email.strip()
        self.telefono = telefono.strip()
        self.validar()
    
    @property
    def cedula(self):
        return self.__cedula
    
    def validar(self):
        if not self.__cedula or len(self.__cedula) < 5:
            raise DatosInvalidosException(f"Cédula inválida: {self.__cedula}")
        if not self.nombre or len(self.nombre) < 3:
            raise DatosInvalidosException(f"Nombre inválido: {self.nombre}")
        if "@" not in self.email or "." not in self.email:
            raise DatosInvalidosException(f"Email inválido: {self.email}")
        if not self.telefono or len(self.telefono) < 7:
            raise DatosInvalidosException(f"Teléfono inválido: {self.telefono}")
    
    def __str__(self):
        return f"Cliente: {self.nombre} | Cédula: {self.cedula} | Email: {self.email}"