from ui.button import Btn
from pygame import Rect

class GameOver:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.buttons = [
            Btn((width // 2 - 100, height // 2 + 80, 200, 50), "PLAY AGAIN", "play_again"),
            Btn((width // 2 - 100, height // 2 + 150, 200, 50), "EXIT", "exit"),
        ]
        self.audio_played = False

    def draw(self, screen):
        screen.draw.filled_rect(Rect(0, 0, self.width, self.height), (0, 0, 0))
        screen.draw.text("GAME OVER", center=(self.width // 2, self.height // 2 - 100), fontsize=80, color="red")
        for button in self.buttons:
            button.draw(screen)

    def click(self, pos):
        for button in self.buttons:
            if button.on_mouse_down(pos):
                return button.action
        return None
