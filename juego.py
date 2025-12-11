import pygame
import random
import sys

pygame.init()
ANCHO, ALTO = 400, 300
screen = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego simple - Mover y Comer")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 24)

# Estado inicial
player = pygame.Rect(180, 130, 20, 20)   # x, y, ancho, alto
vel = 4                                  # velocidad en píxeles por frame
food = pygame.Rect(random.randint(0, ANCHO-10), random.randint(0, ALTO-10), 10, 10)
score = 0

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= vel
    if keys[pygame.K_RIGHT]:
        player.x += vel
    if keys[pygame.K_UP]:
        player.y -= vel
    if keys[pygame.K_DOWN]:
        player.y += vel

    # Mantener dentro de la ventana
    player.x = max(0, min(player.x, ANCHO - player.width))
    player.y = max(0, min(player.y, ALTO - player.height))

    # Colisión con la "comida"
    if player.colliderect(food):
        score += 1
        food.x = random.randint(0, ANCHO - food.width)
        food.y = random.randint(0, ALTO - food.height)

    # Dibujo
    screen.fill((30, 30, 30))                       # fondo oscuro
    pygame.draw.rect(screen, (50, 200, 50), player) # jugador verde
    pygame.draw.rect(screen, (200, 50, 50), food)   # comida roja
    screen.blit(font.render(f"Puntaje: {score}", True, (255,255,255)), (10, 10))

    pygame.display.flip()
    clock.tick(60)