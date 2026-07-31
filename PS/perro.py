import pygame
from enemigo import Enemigo
from rutas import ruta_assets

perro_img = pygame.image.load(ruta_assets("perro.png"))
perro_img = pygame.transform.scale(perro_img, (54,64))

class Perro(Enemigo):

    def __init__(self):
        super().__init__(
            imagen=perro_img,
            velocidad=0.25
        )