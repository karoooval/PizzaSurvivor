import pygame


class Pizza:

    def __init__(self, imagen, x, y, vx, vy):
        self.imagen = imagen
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy

    def mover(self):
        self.x += self.vx
        self.y += self.vy

    def dibujar(self, pantalla):
        pantalla.blit(self.imagen, (self.x, self.y))

    def obtener_rect(self):
        return pygame.Rect(
            self.x,
            self.y,
            self.imagen.get_width(),
            self.imagen.get_height()
        )