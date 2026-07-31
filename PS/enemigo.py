import random
import math
import pygame

class Enemigo:
    def __init__(self, imagen, velocidad):
        self.imagen = imagen
        self.vel = velocidad

        borde = random.randint(0, 3)

        ancho = self.imagen.get_width()
        alto = self.imagen.get_height()

        if borde == 0:
            self.x = random.randint(0, 800 - ancho)
            self.y = -alto

        elif borde == 1:
            self.x = random.randint(0, 800 - ancho)
            self.y = 600

        elif borde == 2:
            self.x = -ancho
            self.y = random.randint(0, 600 - alto)

        else:
            self.x = 800
            self.y = random.randint(0, 600 - alto)


    def mover_hacia(self, objetivo_x, objetivo_y):

        dx = objetivo_x - self.x
        dy = objetivo_y - self.y

        distancia = math.hypot(dx, dy)

        if distancia > 0:
            self.x += dx / distancia * self.vel
            self.y += dy / distancia * self.vel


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