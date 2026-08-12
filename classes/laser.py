class Laser :
    def __init__(self, actor,speed = 500):
        self.actor = actor
        self.speed = speed
    def update(self,dt):
        self.actor.y -=self.speed *dt
    def off_screen(self):
        return self.actor.y<-20
    def draw(self):
        self.actor.draw()