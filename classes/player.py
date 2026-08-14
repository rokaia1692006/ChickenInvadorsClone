import math 

WIDTH = 800
HEIGHT = 800
class Player:
 
    def __init__(self,actors,frames):
        self.actors=actors
        self.frames =frames
        self.state="idle"
        self.center=len(frames)// 2
        self.tilt=self.center
        self.frame = 0
        self.timer = 0
        self.speed = 300
        self.lives = 3
        self.laser = 1
        self.chickens = 0
        self.dead = False
        self.original_y = self.actors.y
        self.bounce_timer = 0
        self.bounce_height = 15
   

    def user_input(self,keys,dt):
        if self.dead :
            return
        move = False
        if keys.left and self.actors.x>40:
            self.actors.x-=self.speed*dt
            self.tilt = max(0,self.tilt-1)
            move =True
        elif keys.right and self.actors.x<WIDTH-40:
            self.actors.x+=self.speed*dt
            self.tilt = min(len(self.frames)-1, self.tilt + 1)
            move =True  
        else:
            if self.tilt < self.center:
                self.tilt += 1
            elif self.tilt > self.center:
                self.tilt -= 1
        if keys.up and self.actors.y>40:
            self.actors.y-=self.speed*dt
            move =True  
        if keys.down and self.actors.y<HEIGHT-40:
            self.actors.y+=self.speed*dt
            move =True  

        if (move ):
            self.set_state( "move")
        
        else:
            self.set_state( "idle")
            self.original_y = self.actors.y
        self.actors.image = self.frames[self.tilt]
        self.actors.angle = 90
    def set_state(self,state):
        if state != self.state:
            self.state = state
            self.frame = 0
    def animate(self, dt):
        self.timer += dt
        if self.state == "idle":
            self.bounce_timer += dt
            bounce_offset = math.sin(self.bounce_timer * 4) * self.bounce_height
            self.actors.y = self.original_y + bounce_offset
        else:
            self.actors.y = self.original_y
        
        if self.timer >= 0.12:
            self.timer = 0
            if self.state == "idle":
                self.frame += self.frame_direction  
            else:
                    frames = self.move_frames
            self.frame = (self.frame + 1) % len(frames)
            self.actors.image = frames[self.frame]



    def eat_chicken(self):
        self.chickens+= 1
        if self.chickens >= 5 and self.lives< 3:
            self.lives += 1
            self.chickens = 0
    def is_dead(self):
        return self.dead
    def powerup(self):
        self.laser= min(self.laser+1,3)

    def damage(self):
        self.lives -= 1
        self.laser = max(1,self.laser-1)
        if self.lives <= 0:
            self.set_state("explode")
            self.dead = True
        return self.dead

    def draw(self):
        self.actors.draw()