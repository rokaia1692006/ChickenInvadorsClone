import pgzrun
from ui.mainMenu import Menu
from classes.player import Player
from ui.game import Game
from ui.midGameMenu import PauseMenu
from classes.laser import Laser
from classes.chicken import Chicken
import random
from classes.chicken import Chicken
from classes.egg import Egg
from classes.chickenF import wing_f, head_f, clothe_f, random_cloth


eggs = []
lasers = []
WIDTH =800
HEIGHT = 800
game = Game()
puase_menu = PauseMenu(WIDTH,HEIGHT)
current_page = "menu"
background_y = 0
player_actor = Actor("spaceship/sprite-2-8")
player_actor.pos=(WIDTH//2,HEIGHT-100)
player_actor.angle = 180 
all_wing = wing_f()
idle_wing = all_wing[:5]
move_wing = all_wing
all_head = head_f()


def make_chicken(x, y, zone):
    chosen_group = random_cloth()
    chosen_clothe= clothe_f(chosen_group)

    layers = {
        "head": Actor(all_head[0]),
        "wings": Actor(idle_wing[0]),
        "clothes": Actor(chosen_clothe[0]),
    }
    animations = {
        "idle": {
            "head": all_head,
            "wings": idle_wing,
            "clothes": chosen_clothe,
        },
        "move": {
            "head": all_head,
            "wings": move_wing,
            "clothes": chosen_clothe,
        },
    }
    chicken = Chicken(layers,animations, zone)
    chicken.set_position(x, y)
    return chicken


chickens = [
    make_chicken(150, 100, (50, 300)),
    make_chicken(600, 100, (450, 750)),
    make_chicken(350, 180, (200, 550)),
]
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
        for laser in lasers:
            laser.draw()
        for chicken in chickens:
            if chicken.alive:
                chicken.draw()
        for egg in eggs:
            egg.draw()
    elif current_page == "paused":
        player.draw()
        game.draw(screen,player)
        puase_menu.draw(screen,WIDTH,HEIGHT)
        for laser in lasers:
            laser.draw()


def update(dt):
    global background_y
    
    if current_page == "playing":
        background_y +=60*dt
        if background_y>=HEIGHT:
            background_y =0
        for chicken in chickens:
            if chicken.alive:
                chicken.movement(dt)
                chicken.animate(dt)
                if chicken.throw_egg(dt):
                    egg_actor = Actor("egg")
                    egg_actor.pos = (chicken.get_x(), chicken.get_y())
                    eggs.append(Egg(egg_actor))

        for egg in eggs:
            egg.update(dt)
        eggs[:] = [e for e in eggs if not e.is_off_screen(HEIGHT)]
        player.user_input(keyboard, dt)
        for laser in lasers:
            laser.update(dt)
        lasers[:] = [laser for laser in lasers if not laser.off_screen()]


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
    if current_page == "playing" and key == keys.SPACE:
        laser_actor = Actor("laser")
        laser_actor.pos = (player.actors.x +70 , player.actors.y - 40)
        lasers.append(Laser(laser_actor))
        sounds.laser.play()
music.play("background")
music.set_volume(0.3)
pgzrun.go()