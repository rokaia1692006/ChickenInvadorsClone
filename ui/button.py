from pygame import Rect

class Btn:
    def __init__(self,rect,label,action):
        self.rect = Rect(rect)
        self.label = label
        self.action = action
    def  on_mouse_down(self,pos):
        return self.rect.collidepoint(pos)
    def draw(self,screen):
        screen.draw.filled_rect(self.rect,(60,60,90))
        screen.draw.text(self.label, center=self.rect.center, fontsize=25)

