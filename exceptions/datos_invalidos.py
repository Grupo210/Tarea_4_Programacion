class DatosInvalidosException(Exception):
    """
    Excepción personalizada para datos inválidos (cédula, nombre, email, teléfono).
    Esto es parte del manejo avanzado de excepciones requerido en el ejercicio.
    """
    def __init__(self, mensaje: str):
        super().__init__(mensaje)
        self.mensaje = mensaje
    def __str__(self):
        return f"[ERROR] DatosInvalidosException: {self.mensaje}"