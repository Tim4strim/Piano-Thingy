from pygame import *
from settings import *

class Button:
    def __init__(self,x,y,width,height,text,action = None):
        self.rect = Rect(x,y,width,height)
        self.text = text
        self.action = action
        self.coloridle = BLUE
        self.colorhover = PURPLE
        self.colorborder = BLACK
        self.textcolor = WHITE

    def draw(self,screen, font):
        mousepos = mouse.get_pos()

        color = self.colorhover if self.rect.collidepoint(mousepos) else self.coloridle
        draw.rect(screen,color,self.rect)
        draw.rect(screen, self.colorborder,self.rect,2)
        textsurf = font.render(self.text, True, self.textcolor)
        textrect = textsurf.get_rect(center = self.rect.center)
        screen.blit(textsurf,textrect)

    def handlevent(self,event):
        if event.type == MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos) and self.action:
                self.action()
