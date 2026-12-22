import pygame
from settings import *
from keys import *
from sounds import *
from buttons import *

pygame.init()

running = True

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

keysrects = createkeysrects(len(KEYS))
pressedkeys = set()

sounds = loadsounds(KEYS)
keyslist = list(KEYS.keys())

buttonfont = font.SysFont("Arial", 24)

def startgame():
    pass

def opensettings():
    pass

def exitgame():
    quit()

buttons = [
    Button(60, 20, 120, 40, "Settings", opensettings)
]


while running:
    for event in pygame.event.get():
        for button in buttons:
            button.handlevent(event)
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos
            for i,rect in enumerate(keysrects):
                if rect.collidepoint(pos):
                    sounds[keyslist[i]].play()
                    pressedkeys.add(i)
        if event.type == pygame.MOUSEBUTTONUP:
            pos = event.pos
            for i,rect in enumerate(keysrects):
                if rect.collidepoint(pos) and i in pressedkeys:
                    pressedkeys.remove(i)
        if event.type == KEYDOWN:
            k = key.name(event.key)
            if k in sounds:
                sounds[k].play()
                index = keyslist.index(k)
                pressedkeys.add(index)
        if event.type == KEYUP:
            k = key.name(event.key)
            if k in sounds:
                index = keyslist.index(k)
                if index in pressedkeys:
                    pressedkeys.remove(index)
    screen.fill(BLACK)
    for button in buttons:
        button.draw(screen, buttonfont)
    drawkeys(screen,keysrects,pressedkeys)
    pygame.display.flip()
    clock.tick(60)