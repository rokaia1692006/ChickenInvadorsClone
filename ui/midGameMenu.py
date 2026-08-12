from pygame import Rect

class PauseButton:
    def __init__(self,rect,label,action):
        self.rect=Rect(rect)
        self.label=label
        self.action=action

    def is_clicked(self,pos):
        return self.rect.collidepoint(pos)

    def draw(self,screen):
        screen.draw.filled_rect(self.rect,(40 , 40 , 60))
        screen.draw.text(self.label,center=self.rect.center , fontsize=25,color="white")


class PauseMenu:
    def __init__(self, width, height):
        self.sound_on = True
        center_x= width // 2
        center_y= height // 2
        self.buttons=[
            PauseButton((center_x-100 , center_y-80 ,200 ,50),"Resume","resume"),
            PauseButton((center_x-100 , center_y-10 ,200 ,50),"Sound: ON","sound"),
            PauseButton((center_x-100 , center_y+60 ,200 ,50),"Exit","exit"),
        ]

    def draw(self,screen,width,height):
        screen.draw.filled_rect(Rect(0 ,0 , width, height) , (0 , 0, 0))
        screen.draw.text("Paused", center=(width//2 , height//2-140), fontsize=50 , color="white")
        for button in self.buttons:
            button.draw(screen)

    def click(self,pos):
        for button in self.buttons:
            if button.is_clicked(pos):
                if button.action == "sound":
                    self.sound_on=not self.sound_on
                    if self.sound_on:
                        button.label = "Sound: ON"
                    else:
                        button.label = "Sound: OFF"
                return button.action
        return None