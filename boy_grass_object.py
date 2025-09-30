from pico2d import *
import random


# Game object class here


def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False


class Grass:
    def __init__(self):
        self.image = load_image('grass.png')
    def draw(self):
        self.image.draw(400, 30)
    def update(self):
        pass


class Boy:
    def __init__(self):
        self.x = random.randint(100, 700)
        self.image = load_image('run_animation.png')
        self.frame = random.randint(0, 7)
    def draw(self):
        self.image.clip_draw(self.frame * 100, 0, 100, 100, self.x, 90)
    def update(self):
        self.x += 5
        self.frame = (self.frame + 1) % 8


class Ball:
    def __init__(self):
        self.size = random.randint(0, 1)
        if self.size:
            self.image = load_image('ball21x21.png')
        else:
            self.image = load_image('ball41x41.png')
        self.x = random.randint(50, 750)
        self.y = 599
        self.speed = random.randint(5, 15)
    def draw(self):
        self.image.draw(self.x, self.y)
    def update(self):
        if self.size:
            self.stop = 60
        else:
            self.stop = 70
        if self.y - self.speed > self.stop:
            self.y -= self.speed
        else:
            self.y = self.stop


def reset_world():
    global running
    running = True
    global world 
    world = []
    grass = Grass()
    world.append(grass)
    team = [Boy() for _ in range(11)]
    world += team
    balls = [Ball() for _ in range(20)]
    world += balls

def update_world():
    for game_object in world:
        game_object.update()

def render_world():
    clear_canvas()
    for game_object in world:
        game_object.draw()
    update_canvas()

open_canvas()
reset_world()
while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)
close_canvas()
