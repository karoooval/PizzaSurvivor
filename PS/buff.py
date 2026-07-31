import random
import pygame
from rutas import ruta_assets

imagen_moneda = pygame.image.load(ruta_assets("moneda.png"))
imagen_moneda = pygame.transform.scale(imagen_moneda, (30, 30))

class Moneda:
    """Power-up recolectable. Si el repartidor la toca, se activa
    el doble de velocidad de disparo por unos segundos. Si no
    la recoge a tiempo, desaparece sola."""

    TIEMPO_DISPONIBLE = 3000  # ms que la moneda permanece en pantalla

    def __init__(self, imagen):
        self.imagen = imagen

        ancho = self.imagen.get_width()
        alto = self.imagen.get_height()

        self.x = random.randint(0, 800 - ancho)
        self.y = random.randint(0, 600 - alto)

        self.tiempo_aparicion = pygame.time.get_ticks()

    def expiro(self, ahora):
        return ahora - self.tiempo_aparicion >= self.TIEMPO_DISPONIBLE

    def dibujar(self, pantalla):
        pantalla.blit(self.imagen, (self.x, self.y))

    def obtener_rect(self):
        return pygame.Rect(
            self.x,
            self.y,
            self.imagen.get_width(),
            self.imagen.get_height()
        )


class BuffVelocidad:
    """Controla el efecto temporal de disparo rápido que se activa
    al recolectar una moneda."""

    DURACION = 7000  # ms que dura el efecto

    def __init__(self):
        self.activo = False
        self.inicio = 0

    def activar(self, ahora):
        self.activo = True
        self.inicio = ahora

    def actualizar(self, ahora):
        if self.activo and ahora - self.inicio >= self.DURACION:
            self.activo = False

    def multiplicador(self):
        return 2 if self.activo else 1