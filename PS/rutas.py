import os

DIRECTORIO_BASE = os.path.dirname(os.path.abspath(__file__))
CARPETA_ASSETS = os.path.join(DIRECTORIO_BASE, "assets")
 
 
def ruta_assets(nombre_archivo):
    """Devuelve la ruta absoluta a un archivo dentro de la carpeta assets/.
 
    Ejemplo: ruta_assets("perro.png") -> ".../Día 10/assets/perro.png"
    """
    return os.path.join(CARPETA_ASSETS, nombre_archivo)