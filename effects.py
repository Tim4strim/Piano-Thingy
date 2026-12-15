from pygame import *
from settings import *

def drawkeyeffect (screen, rect, ispressed = False):
    basecolor = BLACK if not ispressed else BLUE
    bordercolor = PURPLE

    draw.rect(screen, basecolor, rect, border_radius = 8)
    draw.rect(screen, bordercolor, rect, 2, border_radius = 8)