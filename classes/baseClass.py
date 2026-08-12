from pgzero.actor import Actor
from pgzero.keyboard import keyboard
import pgzrun
from pgzero.builtins import Actor, animate, keyboard

class baseClass:
    def __init__ (self,layers,animations):
        self.layers = layers
        self.animations = animations
        self.state = "idle"
        self.frame = 0 
        self.timer = 0 
        self.x = 0
        self.y = 0
    def set_animations(self,animations):
        self.animations = animations
    def set_state(self,state):
       if state != self.state and state in self.animations:
            self.frame = 0 
            self.state= state
    def set_pos(self,x,y):
        self.x= x
        self.y = y
        for actor in self.layers.values():
            layer_actor.pos=(x,y)
    def animate (self,dt):
        self.timer +=dt
        if self.timer >= 0.2:
            self.timer = 0
            frame = self.animations.get(self.state)
            for name_layer, list_F in frame.items():
                self.frame_per_layer(name_layer,list_F)
    def frame_per_layer(self,name_layer,list_F):
        actor = self.layers[name_layer]
        index = self.frame % len( list_F)
        actor.image = list_F[index]
    def draw(self):
        for actor in self.layers.values():
            actor.draw()
    def get_x(self):
        return list(self.layers.values())[0].x

    def get_y(self):
        return list(self.layers.values())[0].y
    def set_position(self, x, y):
        for actor in self.layers.values():
            actor.pos = (x, y)
    

