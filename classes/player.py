import math 
from classes.baseClass import baseClass
WIDTH = 800
HEIGHT = 800
class Player:
    def __init__(self,actor,idle_F,move_F):
        self.actors=actor
        self.idle_F = idle_F
        self.move_F=move_F
        self.state="idle"
        self.frame = 0
        self.timer = 0
        self.speed = 300
        self.lives = 3
        self.laser = 1
        self.chickens = 0
   
    def user_input(self,keys,dt):
        move = False
        if keys.left and self.actor.x>40:
            self.actor.x-=self.speed*dt
            move =True
        if keys.right and self.actor.x<WIDTH-40:
            self.actor.x+=self.speed*dt
            move =True  
        if keys.up and self.actor.y>40:
            self.actor.y-=self.speed*dt
            move =True  
        if keys.down and self.actor.y<HEIGHT-40:
            self.actor.y+=self.speed*dt
            move =True  

        if (move ):
            self.set_state( "move")
        
        else:
            self.set_state( "idle") 
    def set_state(self,state):
        if state != self.state:
            self.state = state
            self.frame = 0
    def animate(self, dt):
        self.timer += dt
        if self.timer >= 0.12:
            self.timer = 0
            if self.state == "idle":
                frames = self.idle_frames  
            else:
                    frames = self.move_frames
            self.frame = (self.frame + 1) % len(frames)
            self.actor.image = frames[self.frame]

    def shoot(self):
        self.shoot_cooldown = 0.3

    def eat_chicken(self):
        self.chickens+= 1
        if self.chickens >= 5 and self.lives< 3:
            self.lives += 1
            self.chickens = 0

    def powerup(self):
        self.laser= min(self.laser+1,3)

    def damage(self):
        self.lives -= 1
        self.laser = max(1,self.laser-1)
        if self.lives <= 0:
            self.set_state("explode")
            self.is_destroyed = True
        return self.is_destroyed

    def draw(self):
        self.actor.draw()