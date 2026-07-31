import pygame
import math
import random
from perro import Perro
from pizza import Pizza
from gato import Gato
from repartidor import Repartidor
from interfaz import Interfaz
from buff import Moneda, BuffVelocidad
from rutas import ruta_assets

#  Inicializar pygame
pygame.init()
pygame.mixer.init()

# Interfaz 
interfaz = Interfaz()

# Música
pygame.mixer.music.load(ruta_assets("MusicaFondo.mp3"))
pygame.mixer.music.set_volume(0.3)   # más baja que los efectos
pygame.mixer.music.play(-1)          # -1 = repetir infinitamente

# Efectos
sonido_disparo = pygame.mixer.Sound(ruta_assets("disparo.mp3"))
sonido_golpe = pygame.mixer.Sound(ruta_assets("golpe.mp3"))
sonido_vida = pygame.mixer.Sound(ruta_assets("vida_perdida.mp3"))

# Volumen de efectos
sonido_disparo.set_volume(1.0)
sonido_golpe.set_volume(0.8)
sonido_vida.set_volume(1.0)


# Crear la pantalla
pantalla = pygame.display.set_mode((800,600))
pygame.display.set_caption("Pizza Survivor")
icono = pygame.image.load(ruta_assets("pizza.png"))
pygame.display.set_icon(icono)

# Fondo
fondo = pygame.image.load(ruta_assets("fondo.png"))
fondo = pygame.transform.scale(fondo, (800, 600))

# Logo (pantalla de inicio)
logo_img = pygame.image.load(ruta_assets("logo.png"))
ancho_logo = 480
alto_logo = int(logo_img.get_height() * (ancho_logo / logo_img.get_width()))
logo_img = pygame.transform.scale(logo_img, (ancho_logo, alto_logo))

# Imagen y velocidad de las pizzas lanzadas
pizza_img = pygame.image.load(ruta_assets("pizza.png"))
pizza_img = pygame.transform.scale(pizza_img, (32, 32))
pizza_velocidad = 1
intervalo_lanzamiento = 2500  # ms entre disparos (el buff lo reduce a la mitad)
 
# Power-up: moneda (duplica la velocidad de disparo por un rato)
moneda_img = pygame.image.load(ruta_assets("moneda.png"))
moneda_img = pygame.transform.scale(moneda_img, (28, 28))

# Estado inicial: pantalla de inicio
repartidor = Repartidor()
enemigos = []
ultimo_enemigo_ms = pygame.time.get_ticks()
pizzas = []
ultima_lanzada_ms = pygame.time.get_ticks()
monedas = []
ultima_moneda_ms = pygame.time.get_ticks()
buff_velocidad = BuffVelocidad()
propina = 0
puntaje = 0
estado = "inicio"
tiempo_inicio = pygame.time.get_ticks()
tiempo_final = 0

def iniciar_juego():
    # reinicia todo el estado del juego para empezar de nuevo
    global repartidor, enemigos, ultimo_enemigo_ms
    global pizzas, ultima_lanzada_ms
    global monedas, ultima_moneda_ms, buff_velocidad, propina
    global puntaje, estado, tiempo_inicio, tiempo_final
 
    repartidor = Repartidor()
 
    enemigos = [random.choice([Perro, Gato])()]
    ultimo_enemigo_ms = pygame.time.get_ticks()
 
    pizzas = []
    ultima_lanzada_ms = pygame.time.get_ticks()
 
    monedas = []
    ultima_moneda_ms = pygame.time.get_ticks()
    buff_velocidad = BuffVelocidad()
    propina = 0
 
    puntaje = 0
    estado = "jugando"
    tiempo_inicio = pygame.time.get_ticks()
    tiempo_final = 0
 
    pygame.mixer.music.play(-1)

def detectar_colisiones():
    global pizzas, enemigos, puntaje # tomar variables de afuera sin crear nuevas internas

    pizzas_sobrevivientes = []
    enemigos_sobrevivientes = list(enemigos)

    for pizza_actual in pizzas:
        pizza_choco = False
        for enemigo_actual in enemigos_sobrevivientes[:]:
            dx = pizza_actual.x - enemigo_actual.x
            dy = pizza_actual.y - enemigo_actual.y
            distancia = math.hypot(dx, dy)
            if distancia < 50:
                pizza_choco = True
                enemigos_sobrevivientes.remove(enemigo_actual)
                puntaje += 1
                sonido_golpe.play()
                break
        if not pizza_choco:
            pizzas_sobrevivientes.append(pizza_actual)
    pizzas = pizzas_sobrevivientes
    enemigos = enemigos_sobrevivientes

def detectar_colision_repartidor():
    global enemigos
    global invulnerable
    global inicio_invulnerabilidad

    if repartidor.invulnerable:
        return

    # Rectángulo del repartidor
    rect_repartidor = repartidor.obtener_rect()

    for e in enemigos[:]:

        # Rectángulo del enemigo
        rect_enemigo = e.obtener_rect()

        if rect_repartidor.colliderect(rect_enemigo):
            repartidor.vidas -= 1
            if repartidor.vidas == 0:
                global estado, tiempo_final

                estado = "terminado"
                tiempo_final = pygame.time.get_ticks()
                pygame.mixer.music.stop()

            sonido_vida.play()
            enemigos.remove(e)

            repartidor.invulnerable = True
            repartidor.inicio_invulnerabilidad = pygame.time.get_ticks()
            break

def detectar_colision_monedas():
    global monedas, propina

    rect_repartidor = repartidor.obtener_rect()

    for m in monedas[:]:
        if rect_repartidor.colliderect(m.obtener_rect()):
            monedas.remove(m)
            propina += 1
            buff_velocidad.activar(pygame.time.get_ticks())

# Loop del juego
se_ejecuta = True
while se_ejecuta:
    # Lanzar pizza automáticamente cada 1000 ms hacia el enemigo más cercano
    ahora = pygame.time.get_ticks()
    buff_velocidad.actualizar(ahora)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            se_ejecuta = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                if estado == "inicio":
                    iniciar_juego()
                elif estado == "terminado":
                    estado = "inicio"
            if event.key == pygame.K_LEFT:
                repartidor.cambio_x = -repartidor.velocidad
            if event.key == pygame.K_RIGHT:
                repartidor.cambio_x = repartidor.velocidad
            if event.key == pygame.K_UP:
                repartidor.cambio_y = -repartidor.velocidad
            if event.key == pygame.K_DOWN:
                repartidor.cambio_y = repartidor.velocidad
        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                repartidor.cambio_x = 0
            if event.key in (pygame.K_UP, pygame.K_DOWN):
                repartidor.cambio_y = 0
    if estado == "jugando":
        repartidor.mover()

    # Mover cada enemigo hacia el repartidor
    if estado == "jugando":
        for e in enemigos:
            e.mover_hacia(repartidor.x, repartidor.y)

    pantalla.blit(fondo, (0,0))

    if estado == "inicio":
        interfaz.mostrar_inicio(pantalla, logo_img)

    if estado != "inicio":
        if ( not repartidor.invulnerable or (ahora // 100) % 2 == 0):
            repartidor.dibujar(pantalla) # debajo del fondo porque es en capas
    
    if repartidor.invulnerable:
        if (
        ahora - repartidor.inicio_invulnerabilidad
        >= repartidor.tiempo_invulnerable
    ):
            repartidor.invulnerable = False

    if ahora - ultima_lanzada_ms >= intervalo_lanzamiento / buff_velocidad.multiplicador() and estado == "jugando":
        ultima_lanzada_ms = ahora
        if len(enemigos) > 0:
            # cuál es el enemigo más cercano
            enemigo_cercano = None
            distancia_minima = float("inf")
            for e in enemigos:
                distancia = math.hypot(
                    repartidor.x - e.x,
                    repartidor.y - e.y
                )
                if distancia < distancia_minima:
                    distancia_minima = distancia
                    enemigo_cercano = e
            # Centro del repartidor
            origen_x = repartidor.x + 32
            origen_y = repartidor.y + 50

            # Centro del enemigo
            origen_x, origen_y = repartidor.obtener_centro()
            destino_x, destino_y = enemigo_cercano.obtener_centro()

            dx = destino_x - origen_x
            dy = destino_y - origen_y
            distancia = math.hypot(dx, dy)

            vx = (dx / distancia) * pizza_velocidad
            vy = (dy / distancia) * pizza_velocidad

            pizzas.append(
                Pizza(
                    pizza_img,
                    origen_x,
                    origen_y,
                    vx,
                    vy
                )
            )
            sonido_disparo.play()

    # agregar nuevo enemigo
    if ahora - ultimo_enemigo_ms >= 2000 and estado == "jugando":
        ultimo_enemigo_ms = ahora
        enemigos.append(random.choice([Perro(), Gato()]))

    # generar una nueva moneda cada 10 segundos
    if ahora - ultima_moneda_ms >= 10000 and estado == "jugando":
        ultima_moneda_ms = ahora
        monedas.append(Moneda(moneda_img))
    
    # las monedas no recolectadas a tiempo desaparecen
    if estado == "jugando":
        monedas = [m for m in monedas if not m.expiro(ahora)]
    
    # mover pizzas
    if estado == "jugando":
        for pizza in pizzas:
            pizza.mover()

    if estado == "jugando":
        detectar_colisiones()

    # dibujar enemigos
        for e in enemigos:
            e.dibujar(pantalla)

    if estado != "inicio":
        for pizza in pizzas:
            pizza.dibujar(pantalla)
 
        for m in monedas:
            m.dibujar(pantalla)
        if estado == "jugando":
            detectar_colision_monedas()
 
        if estado == "jugando":
            detectar_colision_repartidor()
 
        for i in range(repartidor.vidas):
            pantalla.blit(interfaz.corazon, (10 + i * 36, 10))
    if estado == "jugando":
        interfaz.mostrar_tiempo(pantalla, tiempo_inicio, tiempo_final, estado)
        interfaz.mostrar_puntaje(pantalla, puntaje)
        interfaz.mostrar_propina(pantalla, propina)
    if estado == "terminado":
        interfaz.mostrar_game_over(pantalla, puntaje, propina, tiempo_inicio, tiempo_final)
    pygame.display.update() # para mostrar lo que se agregamos

pygame.quit()