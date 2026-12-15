from pygame import *
from effects import *

def drawkeys(screen,keysrects, pressedkeys):
    for i, rect in enumerate(keysrects):
        ispressed = i in pressedkeys
        drawkeyeffect(screen,rect,ispressed)

def createkeysrects(
    numkeys,
    startx = 50,
    starty = 100,
    keywidth = 100,
    keyheight = 200):
    rects = []
    for i in range(numkeys):
        x = startx + i * keywidth
        rects.append(Rect(x,starty,keywidth,keyheight))
    return rects
