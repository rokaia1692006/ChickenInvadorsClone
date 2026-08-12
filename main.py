import pgzrun
from ui.mainMenu import Menu


WIDTH =800
HEIGHT = 800
curent_page = "menu"
background_y = 0
menu = Menu(WIDTH)
def draw():
    screen.clear()
    screen.blit("background", (0,background_y))
    screen.blit("background", (0,background_y + HEIGHT))
    if curent_page == "menu":
        menu.draw(screen, WIDTH)


def update(dt):
    global background_y
    background_y -=60*dt
    if background_y<=-WIDTH:
        background_y =0


def on_mouse_down(pos):
    global curent_page
    if curent_page == "menu":
        user_input = menu.Clicking(pos)
        if user_input == "start":
            curent_page = "playing"
        elif user_input == "exit":
            exit()
        elif user_input == "sound":
            if menu.sound_on:
                music.unpause()
            else:
                music.pause()
music.play("background")
music.set_volume(0.3)
pgzrun.go()