import pgzrun
from ui.mainMenu import Menu
from classes.player import Player
from ui.game import Game
from ui.midGameMenu import PauseMenu

WIDTH =800
HEIGHT = 800
game = Game()
puase_menu = PauseMenu(WIDTH,HEIGHT)
current_page = "menu"
background_y = 0
player_actor = Actor("spaceship/sprite-2-8")
player_actor.pos=(WIDTH//2,HEIGHT-100)
player_actor.angle = 180 
def ship_frames():
    frame = {1:10,2:11,3:10,4:2}
    frames =[]
    for f in sorted(frame):
        for n in range (1,frame[f]+1):
            frames.append(f"spaceship/sprite-{f}-{n}")
    return frames
player = Player(player_actor,ship_frames())

menu = Menu(WIDTH)

def draw():
    screen.clear()
    screen.blit("background", (0,background_y))
    screen.blit("background", (0,background_y -HEIGHT))
    if current_page == "menu":
        menu.draw(screen, WIDTH)
    elif current_page=="playing":
        player.draw()
        game.draw(screen,player)
    elif current_page == "paused":
        player.draw()
        game.draw(screen,player)
        puase_menu.draw(screen,WIDTH,HEIGHT)


def update(dt):
    global background_y
    
    if current_page == "playing":
        background_y +=60*dt
        if background_y>=HEIGHT:
            background_y =0
   
        player.user_input(keyboard, dt)


def on_mouse_down(pos):
    global current_page
    if current_page == "menu":
        user_input = menu.Clicking(pos)
        if user_input == "start":
            current_page = "playing"
        elif user_input == "exit":
            exit()
        elif user_input == "sound":
            if menu.sound_on:
                music.unpause()
            else:
                music.pause()
    elif current_page == "paused":
            action = puase_menu.click(pos)
            if action == "resume":
                current_page = "playing"
            elif action == "exit":
                exit()
            elif action == "sound":
                if puase_menu.sound_on:
                    music.unpause()
                else:
                    music.pause()
def on_key_down(key):
    global current_page
    if key == keys.ESCAPE:
        if current_page =="playing":
            current_page="paused"
        elif current_page =="paused":
            current_page="playing"
music.play("background")
music.set_volume(0.3)
pgzrun.go()