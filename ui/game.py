class Game:
    def __init__(self):
        self.score = 0
    def increas_score(self,amount):
        self.score +=amount
    def draw(self,screen,player):
        for i in range(player.lives):
            screen.blit("hearth",(20+i*40,20))
        screen.draw.text(f"Score= {self.score}", topleft=(20, 60), fontsize=30, color="white")
        screen.draw.text(f"Laser= {player.laser}", topleft=(20, 95), fontsize=30, color="white")