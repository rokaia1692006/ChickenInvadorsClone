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
        self.base_x = 0
        self.base_y = 0
        self.frame_direction = 1
    def set_animations(self,animations):
        self.animations = animations
    def set_state(self,state):
       if state != self.state and state in self.animations:
            self.frame = 0 
            self.state= state
  
    def animate (self,dt):
        self.timer +=dt
        if self.timer >= 0.1:
            self.timer = 0
            
            self.frame += self.frame_direction
            frames = self.animations.get(self.state)
            reached_max= max(len(frame) for frame in frames.values())
            if self.frame >= reached_max -1 or self.frame<=0:
                self.frame_direction*=-1
            for name_layer, list_F in frames.items():
                self.frame_per_layer(name_layer, list_F)
      
          
    def frame_per_layer(self,name_layer,list_F):
        actor = self.layers[name_layer]
        index = self.frame % len( list_F)
        actor.image = list_F[index]
    def draw(self):
        for actor in self.layers.values():
            actor.draw()
    def get_x(self):
        return self.base_x


    def get_y(self):
        return self.base_y
    def set_position(self, x, y):
        self.base_x = x
        self.base_y = y
        offsets = {"head": (0, -45), "wings": (0, 0), "clothes": (0, 0)}
        for name, actor in self.layers.items():
            offset_x, offset_y = offsets.get(name, (0, 0))
            actor.pos = (x + offset_x, y + offset_y)
