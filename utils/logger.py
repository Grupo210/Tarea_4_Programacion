import datetime
import os

class Logger:
    """Clase para guardar los errores y eventos en un archivo"""
    
    def __init__(self):
        self.archivo_log = "logs_errores.txt"
        # Crear el archivo si no existe
        if not os.path.exists(self.archivo_log):
            with open(self.archivo_log, "w", encoding="utf-8") as f:
                f.write("=== LOG DE ERRORES Y EVENTOS - SISTEMA RESERVAS FJ ===\n\n")
    
    def registrar(self, mensaje, tipo="INFO"):
        """Registra un mensaje en el archivo"""
        fecha_hora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        linea = f"[{fecha_hora}] {tipo}: {mensaje}\n"
        
        try:
            with open(self.archivo_log, "a", encoding="utf-8") as f:
                f.write(linea)
            print(f"📝 Registrado: {mensaje}")
        except:
            print("No se pudo escribir en el log")
    
    def registrar_error(self, error):
        """Registra excepciones"""
        self.registrar(f"ERROR: {error}", "ERROR")


# Crear una sola instancia (singleton)
logger = Logger()