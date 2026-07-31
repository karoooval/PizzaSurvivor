import pygame
from enemigo import Enemigo
from rutas import ruta_assets

gato_img = pygame.image.load(ruta_assets("gato.png"))
gato_img = pygame.transform.scale(gato_img, (42, 52))

class Gato(Enemigo):

    def __init__(self):
        super().__init__(
            imagen=gato_img,
            velocidad=0.3
        )