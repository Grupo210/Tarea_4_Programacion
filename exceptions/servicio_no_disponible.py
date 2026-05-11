class ServicioNoDisponibleException(Exception):
    """Excepción cuando hay problema con un servicio"""
    
    def __init__(self, mensaje):
        super().__init__(mensaje)
        self.mensaje = mensaje
    
    def __str__(self):
        return f"❌ ServicioNoDisponibleException: {self.mensaje}"