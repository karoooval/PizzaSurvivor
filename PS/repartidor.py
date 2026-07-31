import pygame
from rutas import ruta_assets

repartidor_img = pygame.image.load(ruta_assets("repartidor.png"))
repartidor_img = pygame.transform.scale(repartidor_img, (64, 100))


class Repartidor:

    def __init__(self):
        self.imagen = repartidor_img

        self.x = 368
        self.y = 440

        self.cambio_x = 0
        self.cambio_y = 0

        self.velocidad = 0.5

        self.vidas = 3

        self.invulnerable = False
        self.tiempo_invulnerable = 1000
        self.inicio_invulnerabilidad = 0

    def mover(self):
        self.x += self.cambio_x
        self.y += self.cambio_y

        if self.x < 0:
            self.x = 0
        elif self.x > 736:
            self.x = 736

        if self.y < 0:
            self.y = 0
        elif self.y > 500:
            self.y = 500

    def dibujar(self, pantalla):
        pantalla.blit(self.imagen, (self.x, self.y))

    def obtener_rect(self):
        return pygame.Rect(
            self.x,
            self.y,
            self.imagen.get_width(),
            self.imagen.get_height()
        )

    def obtener_centro(self):
        return (
            self.x + self.imagen.get_width() / 2,
            self.y + self.imagen.get_height() / 2
        )