from classes.baseClass import baseClass
import random
class Chicken(baseClass):
    def __init__(self,layers,animations,area,speed =50):
        super().__init__(layers,animations)
        self.area = area 
        self.speed = speed
        self.direction  = random.choice([-1, 1])
        self.alive = True
        self.dying = False 
        self.egg_timer = random.uniform(1.5, 3.0)
        self.frame = random.randint(0, 10)
    def movement (self,dt):
        new_x = self.get_x()+self.speed * self.direction *dt
        self.set_position(new_x,self.get_y())
        self.set_state("move")
        if new_x <= self.area[0] or new_x >= self.area[1]:
            self.direction *=-1
    def throw_egg(self ,dt):
        self.egg_timer -=dt
        if self.egg_timer <=0:
            self.egg_timer = random.uniform(1.5, 3.0)
            return True
        return False
    def hit(self):
        self.dying = True
        self.death_timer = 0.4  
        return random.choices(["leg", "nothing"], weights=[50, 50])[0]

    def update_death(self, dt):
        if self.dying:
            self.death_timer -= dt
            if self.death_timer <= 0:
                self.alive = False
    def draw(self):
        for name in ["wings", "clothes", "head"]:
            self.layers[name].draw()