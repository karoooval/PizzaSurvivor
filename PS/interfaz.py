import pygame
from rutas import ruta_assets


class Interfaz:

    def __init__(self):

        self.fuente = pygame.font.Font(None, 36)
        self.fuente_mediana = pygame.font.Font(None, 48)
        self.fuente_grande = pygame.font.Font(None, 90)

        self.corazon = pygame.image.load(ruta_assets("corazon.png"))
        self.corazon = pygame.transform.scale(
            self.corazon,
            (32, 32)
        )

    def mostrar_puntaje(self, pantalla, puntaje):

        texto = self.fuente.render(
            f"Puntaje: {puntaje}",
            True,
            (255,255,255)
        )

        pantalla.blit(texto, (650,10))

    def mostrar_propina(self, pantalla, propina):
 
        texto = self.fuente.render(
            f"Propina: ${propina}",
            True,
            (255,215,0)
        )
 
        pantalla.blit(texto, (650,45))

    def mostrar_tiempo(
        self,
        pantalla,
        tiempo_inicio,
        tiempo_final,
        estado
    ):

        if estado == "jugando":
            tiempo_ms = pygame.time.get_ticks() - tiempo_inicio
        else:
            tiempo_ms = tiempo_final - tiempo_inicio

        segundos = tiempo_ms // 1000
        minutos = segundos // 60
        segundos %= 60

        texto = self.fuente.render(
            f"Tiempo: {minutos}:{segundos:02}",
            True,
            (255,255,255)
        )

        pantalla.blit(
            texto,
            texto.get_rect(center=(400,30))
        )


    def mostrar_vidas(self, pantalla, vidas):

        for i in range(vidas):
            pantalla.blit(
                self.corazon,
                (10 + i*36, 10)
            )

    def mostrar_inicio(self, pantalla, logo):

        pantalla.blit(
            logo,
            logo.get_rect(center=(400, 240))
        )

        texto = self.fuente_mediana.render(
            "Presiona ENTER para iniciar",
            True,
            (255,255,255)
        )

        pantalla.blit(
            texto,
            texto.get_rect(center=(400, 480))
        )


    def mostrar_game_over(
        self,
        pantalla,
        puntaje,
        propina,
        tiempo_inicio,
        tiempo_final
    ):

        game_over = self.fuente_grande.render(
            "GAME OVER",
            True,
            (255,0,0)
        )

        pantalla.blit(
            game_over,
            game_over.get_rect(center=(400,220))
        )

        texto_puntaje = self.fuente_mediana.render(
            f"Puntaje: {puntaje}",
            True,
            (255,255,255)
        )

        pantalla.blit(
            texto_puntaje,
            texto_puntaje.get_rect(center=(400,310))
        )

        tiempo_ms = tiempo_final - tiempo_inicio

        segundos = tiempo_ms // 1000
        minutos = segundos // 60
        segundos %= 60

        texto_tiempo = self.fuente_mediana.render(
            f"Tiempo sobrevivido: {minutos}:{segundos:02}",
            True,
            (255,255,255)
        )

        pantalla.blit(
            texto_tiempo,
            texto_tiempo.get_rect(center=(400,360))
        )
        
        texto_propina = self.fuente_mediana.render(
            f"Propina: ${propina}",
            True,
            (255,215,0)
        )

        pantalla.blit(
            texto_propina,
            texto_propina.get_rect(center=(400,410))
        )