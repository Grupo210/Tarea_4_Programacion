class ReservaInvalidaException(Exception):
    """Excepción para problemas con las reservas"""
    
    def __init__(self, mensaje):
        super().__init__(mensaje)
        self.mensaje = mensaje
    
    def __str__(self):
        return f"❌ ReservaInvalidaException: {self.mensaje}"