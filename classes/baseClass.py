from pgzero.actor import Actor
from pgzero.keyboard import keyboard
import pgzrun
from pgzero.builtins import Actor, animate, keyboard

class baseClass:
    def __init__ (self, actor,Animation):
        self.actor = actor
        self.animations = Animation 
        self.state = "idle"
        self.frame = 0 
        self.timer = 0 
  
    def draw(self):
        self.actor.draw()
    

