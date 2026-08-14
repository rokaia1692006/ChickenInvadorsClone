class Leg:
    def __init__(self,actor,speed = 200):
        self.actor = actor
        self.speed = speed
    def update(self,dt):
        self.actor.y+=self.speed*dt
    def off_screen(self,height):
        return self.actor.y>height+20
    def draw(self):
        self.actor.draw()