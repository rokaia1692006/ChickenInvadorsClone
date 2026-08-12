from ui.button import Btn

class Menu:
    def __init__(self,width):
        self.buttons = [
            Btn((width //2-100,220, 200, 50), "SAVE THE WORLD","start"),
            Btn((width // 2-100,290, 200, 50), "Sound: ON", "sound"),
            Btn((width // 2-100,360, 200, 50), "Exit", "exit"),
        ]
        self.sound_on = True
    def draw(self,screen,width):
            for button in self.buttons:
                button.draw(screen)
    def Clicking(self,pos):
            for button in self.buttons:
                if button.on_mouse_down(pos):
                    if button.action == "sound":
                        self.sound_on = not self.sound_on
                        if self.sound_on:
                            button.label = "Sound: ON"
                        else:
                             button.label = "Sound: OFF"
                    return button.action
            return None
