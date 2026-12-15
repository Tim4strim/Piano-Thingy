import pygame
from settings import *
from keys import *

pygame.init()

running = True

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

keysrects = createkeysrects(len(KEYS))
pressedkeys = set()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(BLACK)
    drawkeys(screen,keysrects,pressedkeys)
    pygame.display.flip()
    clock.tick(60)