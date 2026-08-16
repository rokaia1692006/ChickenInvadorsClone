import pgzrun
from ui.mainMenu import Menu
from classes.player import Player
from ui.game import Game
from ui.midGameMenu import PauseMenu
from ui.gameOver import GameOver
from ui.youWin import YouWin
from classes.laser import Laser
from classes.chicken import Chicken
import random
from classes.chicken import Chicken
from classes.egg import Egg
from classes.chickenF import wing_f, head_f, clothe_f, random_cloth
from classes.leg import Leg
sound_on = True
legs = []
eggs = []
lasers = []
WIDTH =800
HEIGHT = 800
game = Game()
puase_menu = PauseMenu(WIDTH,HEIGHT)
game_over_menu = GameOver(WIDTH, HEIGHT)
you_win_menu = YouWin(WIDTH, HEIGHT)
current_page = "menu"
background_y = 0
player_actor = Actor("spaceship/sprite-2-8")
player_actor.pos=(WIDTH//2,HEIGHT-100)
player_actor.angle = 180 
all_wing = wing_f()
idle_wing = all_wing[:5]
move_wing = all_wing
all_head = head_f()
def play_sound(name):
    if sound_on:
        getattr(sounds, name).play()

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

def reset_game():
    global legs, eggs, lasers, game, player, background_y, chickens
    legs = []
    eggs = []
    lasers = []
    background_y = 0
    game = Game()
    player_actor.pos = (WIDTH//2, HEIGHT-100)
    player = Player(player_actor, ship_frames())
    chickens = [
        make_chicken(150, 100, (50, 300)),
        make_chicken(600, 100, (450, 750)),
        make_chicken(350, 180, (200, 550)),
    ]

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
        for leg in legs:
            leg.draw()
    elif current_page == "paused":
        player.draw()
        game.draw(screen,player)
        puase_menu.draw(screen,WIDTH,HEIGHT)
        for laser in lasers:
            laser.draw()
    elif current_page == "gameover":
        game_over_menu.draw(screen)
    elif current_page == "victory":
        you_win_menu.draw(screen)


def update(dt):
    global background_y,current_page
    
    if current_page == "playing" and player.is_dead():
        current_page = "gameover"
        play_sound("gameover")
    
    if current_page == "playing" and all(not chicken.alive for chicken in chickens):
        current_page = "victory"
        play_sound("victory")
    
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
                    play_sound("eggdrop")
                    eggs.append(Egg(egg_actor))
            

        
        hits = []
        for laser in lasers :
            for chicken in chickens:
                if chicken.alive and laser.actor.colliderect(chicken.layers["clothes"]):
                    drop = chicken.hit()
                    
                    play_sound("cluck")
                    hits.append(laser)
                    if drop == "leg":
                        l_actor = Actor("chickenleg")
                        l_actor.pos = (chicken.get_x(),chicken.get_y())
                        legs.append(Leg(l_actor))
                    break
        lasers[:] = [laser for laser in lasers if laser not in hits]
        chickens[:] = [c for c in chickens if not getattr(c, "dying", False)]
        for egg in eggs:
            if not player.is_dead() and player.actors.colliderect(egg.actor):
                destroyed = player.damage()
                eggs.remove(egg)
                if destroyed:
                    play_sound("explosion")
                else :
                    play_sound("splat")

                break
        for leg in legs:
            if player.actors.colliderect(leg.actor):
                if player.actors.colliderect(leg.actor):
                    game.increas_score(10)
                    play_sound("eating3")
                    legs.remove(leg)
                    break
        for egg in eggs:
            egg.update(dt)
        eggs[:] = [e for e in eggs if not e.is_off_screen(HEIGHT)]
        player.user_input(keyboard, dt)
        for laser in lasers:
            laser.update(dt)
        lasers[:] = [laser for laser in lasers if not laser.off_screen()]
        for leg in legs:
            leg.update(dt)
        legs[:] = [leg for leg in legs if not leg.off_screen(HEIGHT)]

def on_mouse_down(pos):
    global current_page, sound_on
    if current_page == "menu":
        user_input = menu.Clicking(pos)
        if user_input == "start":
            current_page = "playing"
        elif user_input == "exit":
            exit()
        elif user_input == "sound":
            sound_on = menu.sound_on
            if sound_on:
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
            sound_on = puase_menu.sound_on
            if sound_on:
                music.unpause()
            else:
                music.pause()
    elif current_page == "gameover":
        action = game_over_menu.click(pos)
        if action == "play_again":
            music.stop()
            sounds.gameover.stop()
            reset_game()
            music.play("background")
            music.set_volume(0.12)
            if not sound_on:
                music.pause()
            current_page = "playing"
        elif action == "exit":
            exit()
    elif current_page == "victory":
        action = you_win_menu.click(pos)
        if action == "play_again":
            music.stop()
            sounds.victory.stop()
            reset_game()
            music.play("background")
            music.set_volume(0.12)
            if not sound_on:
                music.pause()
            current_page = "playing"
        elif action == "exit":
            exit()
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
        play_sound("laser")
music.play("background")
music.set_volume(0.12)
pgzrun.go()