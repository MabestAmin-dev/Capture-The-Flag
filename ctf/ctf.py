import math
from os import path
import pygame
from pygame.locals import *
from pygame.color import *
import pymunk
import copy
from pygame import mixer
import time

# ----- Initialisation -----#

# -- Initialise the display
pygame.init()
pygame.display.set_mode()

# -- Initialise the clock
clock = pygame.time.Clock()

# -- Initialise the physics engine
space = pymunk.Space()
space.gravity = (0.0,  0.0)
space.damping = 0.1  # Adds friction to the ground for all objects

# -- Import from the ctf framework
import ai
import images
import gameobjects
import maps
import sys

# -- Constants
FRAMERATE = 50

# -- Colors
black = (0, 0, 0)
white = (255, 255, 255)
red = (255, 0, 0)
global rond
rond = 0


def text_objects(text, font):
    """ Make a text object. """
    text_surface = font.render(text, True, white)
    return text_surface, text_surface.get_rect()


def font(x):
    """ Returns font in desired size """
    return pygame.font.SysFont('franklingothicmedium', x)


def game_intro():
    """ Welcome screen for game intro. """
    intro = True
    current_map = maps.map0
    image = images.load_image("varsta_grabbarna.jpg")
    screen = pygame.display.set_mode(current_map.rect().size)
    screen_w, screen_h = pygame.display.get_surface().get_size()
    while intro:
        screen.blit(image, (0, 0))
        text1_font_size = font(25)
        text1_surface, text1_rect = text_objects \
            ("Capture the flag", text1_font_size)
        text1_rect.center = ((screen_w/2), (screen_h/2))
        screen.blit(text1_surface, text1_rect)
        text2_font_size = font(15)
        text2_surface, text2_rect = text_objects \
            ("PRESS SPACE TO CONTINUE", text2_font_size)
        text2_rect.center = ((screen_w/2), ((screen_h/2) + 25))
        screen.blit(text2_surface, text2_rect)
        pygame.display.update()
        clock.tick(15)
        for event in pygame.event.get():
            if event.type == QUIT or \
                (event.type == KEYDOWN and event.key == K_ESCAPE):
                pygame.quit()
                quit()
            elif (event.type == KEYDOWN and event.key == K_SPACE):
                return game_selection_screen()


def game_selection_screen():
    """ Selecting the different game maps. """
    number_pressed = 0
    selection = True
    while selection:
        for event in pygame.event.get():
            if number_pressed == 0:
                image = images.load_image('map0.png')
                current_map = maps.map0
                screen = pygame.display.set_mode(current_map.rect().size)
                screen_w, screen_h = pygame.display.get_surface().get_size()
                screen.blit(image, (0, 0))
                text1_font_size = font(25)
                text1_surface, text1_rect = text_objects \
                    ("CHOOSE MAP", text1_font_size)
                text1_rect.center = ((screen_w/2), (screen_h/2) - 50)
                screen.blit(text1_surface, text1_rect)
                text2_font_size = font(15)
                text2_surface, text2_rect = text_objects \
                    ("SCROLL WITH ARROWS TO CHANGE MAP", text2_font_size)
                text2_rect.center = ((screen_w/2), ((screen_h/2) + 0))
                screen.blit(text2_surface, text2_rect)
                text3_font_size = font(20)
                text3_surface, text3_rect = text_objects \
                    ("PRESS SPACE TO CHOOSE MAP", text3_font_size)
                text3_rect.center = ((screen_w/2), ((screen_h/2) + 50))
                screen.blit(text3_surface, text3_rect)
                pygame.display.update()
                clock.tick(15)
                if (event.type == KEYDOWN and event.key == K_SPACE):
                    return current_map
            elif number_pressed == 1:
                image = images.load_image('map1.png')
                current_map = maps.map1
                screen = pygame.display.set_mode(current_map.rect().size)
                screen_w, screen_h = pygame.display.get_surface().get_size()
                screen.blit(image, (0, 0))
                text1_font_size = font(25)
                text1_surface, text1_rect = text_objects \
                    ("CHOOSE MAP", text1_font_size)
                text1_rect.center = ((screen_w/2), (screen_h/2) - 50)
                screen.blit(text1_surface, text1_rect)
                text2_font_size = font(15)
                text2_surface, text2_rect = text_objects \
                    ("SCROLL WITH ARROWS TO CHANGE MAP", text2_font_size)
                text2_rect.center = ((screen_w/2), ((screen_h/2) + 0))
                screen.blit(text2_surface, text2_rect)
                text3_font_size = font(20)
                text3_surface, text3_rect = text_objects \
                    ("PRESS SPACE TO CHOOSE MAP", text3_font_size)
                text3_rect.center = ((screen_w/2), ((screen_h/2) + 50))
                screen.blit(text3_surface, text3_rect)
                pygame.display.update()
                clock.tick(15)
                if (event.type == KEYDOWN and event.key == K_SPACE):
                    return current_map
            elif number_pressed == 2:
                image = images.load_image('map2.png')
                current_map = maps.map2
                screen = pygame.display.set_mode(current_map.rect().size)
                screen_w, screen_h = pygame.display.get_surface().get_size()
                screen.blit(image, (0, 0))
                text1_font_size = font(25)
                text1_surface, text1_rect = text_objects \
                    ("CHOOSE MAP", text1_font_size)
                text1_rect.center = ((screen_w/2), (screen_h/2) - 50)
                screen.blit(text1_surface, text1_rect)
                text2_font_size = font(15)
                text2_surface, text2_rect = text_objects \
                    ("SCROLL WITH ARROWS TO CHANGE MAP", text2_font_size)
                text2_rect.center = ((screen_w/2), ((screen_h/2) + 0))
                screen.blit(text2_surface, text2_rect)
                text3_font_size = font(20)
                text3_surface, text3_rect = text_objects \
                    ("PRESS SPACE TO CHOOSE MAP", text3_font_size)
                text3_rect.center = ((screen_w/2), ((screen_h/2) + 50))
                screen.blit(text3_surface, text3_rect)
                pygame.display.update()
                clock.tick(15)
                if (event.type == KEYDOWN and event.key == K_SPACE):
                    return current_map
            if (event.type == KEYDOWN and event.key == K_RIGHT):
                if number_pressed == 2:
                    number_pressed = 0
                else:
                    number_pressed += 1
            elif (event.type == KEYDOWN and event.key == K_LEFT):
                if number_pressed == 0:
                    number_pressed = 2
                else:
                    number_pressed -= 1
            elif event.type == QUIT or (event.type == KEYDOWN and \
                event.key == K_ESCAPE):
                pygame.quit()
                quit()


#   Define the current level
current_map         = game_intro()
#   List of all game objects
game_objects_list   = []
tanks_list          = []
bullet_list         = []
ai_list             = []
moving_list         = [0, 0]
moving_list2        = [0, 0]


# -- Resize the screen to the size of the current level
screen = pygame.display.set_mode(current_map.rect().size)
screen_w, screen_h = pygame.display.get_surface().get_size()


def choose_player_mode():
    """ Screen for choosing player mode. """
    number_pressed = 0
    selection = True
    while selection:
        for event in pygame.event.get():
            if number_pressed == 0:
                player_mode = "singleplayer"
                if current_map == maps.map0:
                    image = images.load_image('map0.png')
                elif current_map == maps.map1:
                    image = images.load_image('map1.png')
                elif current_map == maps.map2:
                    image = images.load_image('map2.png')
                screen = pygame.display.set_mode(current_map.rect().size)
                screen_w, screen_h = pygame.display.get_surface().get_size()
                screen.blit(image, (0, 0))
                text1_font_size = font(25)
                text1_surface, text1_rect = text_objects \
                    ("SINGLEPLAYER", text1_font_size)
                text1_rect.center = ((screen_w/2), (screen_h/2) - 50)
                screen.blit(text1_surface, text1_rect)
                text2_font_size = font(13)
                text2_surface, text2_rect = text_objects \
                    ("SCROLL WITH ARROWS TO CHANGE GAMEMODE", text2_font_size)
                text2_rect.center = ((screen_w/2), ((screen_h/2) + 0))
                screen.blit(text2_surface, text2_rect)
                text3_font_size = font(15)
                text3_surface, text3_rect = text_objects \
                    ("PRESS SPACE SELECT GAMEMODE", text3_font_size)
                text3_rect.center = ((screen_w/2), ((screen_h/2) + 50))
                screen.blit(text3_surface, text3_rect)
                pygame.display.update()
                clock.tick(15)
                if (event.type == KEYDOWN and event.key == K_SPACE):
                    return player_mode
            elif number_pressed == 1:
                player_mode = "hot multiplayer"
                if current_map == maps.map0:
                    image = images.load_image('map0.png')
                elif current_map == maps.map1:
                    image = images.load_image('map1.png')
                elif current_map == maps.map2:
                    image = images.load_image('map2.png')
                screen = pygame.display.set_mode(current_map.rect().size)
                screen_w, screen_h = pygame.display.get_surface().get_size()
                screen.blit(image, (0, 0))
                text1_font_size = font(25)
                text1_surface, text1_rect = text_objects \
                    ("MULTIPLAYER", text1_font_size)
                text1_rect.center = ((screen_w/2), (screen_h/2) - 50)
                screen.blit(text1_surface, text1_rect)
                text2_font_size = font(13)
                text2_surface, text2_rect = text_objects \
                    ("SCROLL WITH ARROWS TO CHANGE GAMEMODE", text2_font_size)
                text2_rect.center = ((screen_w/2), ((screen_h/2) + 0))
                screen.blit(text2_surface, text2_rect)
                text3_font_size = font(15)
                text3_surface, text3_rect = text_objects \
                    ("PRESS SPACE SELECT GAMEMODE", text3_font_size)
                text3_rect.center = ((screen_w/2), ((screen_h/2) + 50))
                screen.blit(text3_surface, text3_rect)
                pygame.display.update()
                clock.tick(15)
                if (event.type == KEYDOWN and event.key == K_SPACE):
                    return player_mode
            if (event.type == KEYDOWN and event.key == K_RIGHT):
                if number_pressed == 1:
                    number_pressed = 0
                else:
                    number_pressed += 1
            elif (event.type == KEYDOWN and event.key == K_LEFT):
                if number_pressed == 0:
                    number_pressed = 1
                else:
                    number_pressed -= 1
            elif event.type == QUIT or (event.type == KEYDOWN and \
                 event.key == K_ESCAPE):
                pygame.quit()
                quit()


def choose_ai_diff():
    """ Screen for choosing difficullty level. """
    number_pressed = 0
    selection = True
    while selection:
        for event in pygame.event.get():
            if number_pressed == 0:
                ai_diff = "Easy"
                if current_map == maps.map0:
                    image = images.load_image('map0.png')
                elif current_map == maps.map1:
                    image = images.load_image('map1.png')
                elif current_map == maps.map2:
                    image = images.load_image('map2.png')
                screen = pygame.display.set_mode(current_map.rect().size)
                screen_w, screen_h = pygame.display.get_surface().get_size()
                screen.blit(image, (0, 0))
                text1_font_size = font(25)
                text1_surface, text1_rect = \
                    text_objects("EASY", text1_font_size)
                text1_rect.center = ((screen_w/2), (screen_h/2) - 50)
                screen.blit(text1_surface, text1_rect)
                text2_font_size = font(13)
                text2_surface, text2_rect = text_objects ( \
                    "SCROLL WITH ARROWS TO CHANGE DIFFICULTY", text2_font_size)
                text2_rect.center = ((screen_w/2), ((screen_h/2) + 0))
                screen.blit(text2_surface, text2_rect)
                text3_font_size = font(15)
                text3_surface, text3_rect = text_objects \
                    ("PRESS SPACE SELECT DIFFICULTY", text3_font_size)
                text3_rect.center = ((screen_w/2), ((screen_h/2) + 50))
                screen.blit(text3_surface, text3_rect)
                pygame.display.update()
                clock.tick(15)
                if (event.type == KEYDOWN and event.key == K_SPACE):
                    return ai_diff
            elif number_pressed == 1:
                ai_diff = "Medium"
                if current_map == maps.map0:
                    image = images.load_image('map0.png')
                elif current_map == maps.map1:
                    image = images.load_image('map1.png')
                elif current_map == maps.map2:
                    image = images.load_image('map2.png')
                screen = pygame.display.set_mode(current_map.rect().size)
                screen_w, screen_h = pygame.display.get_surface().get_size()
                screen.blit(image, (0, 0))
                text1_font_size = font(25)
                text1_surface, text1_rect = \
                    text_objects("MEDIUM", text1_font_size)
                text1_rect.center = ((screen_w/2), (screen_h/2) - 50)
                screen.blit(text1_surface, text1_rect)
                text2_font_size = font(13)
                text2_surface, text2_rect = text_objects\
                    ("SCROLL WITH ARROWS TO CHANGE DIFFICULTY",
                text2_font_size)
                text2_rect.center = ((screen_w/2), ((screen_h/2) + 0))
                screen.blit(text2_surface, text2_rect)
                text3_font_size = font(15)
                text3_surface, text3_rect = text_objects \
                    ("PRESS SPACE SELECT DIFFICULTY", text3_font_size)
                text3_rect.center = ((screen_w/2), ((screen_h/2) + 50))
                screen.blit(text3_surface, text3_rect)
                pygame.display.update()
                clock.tick(15)
                if (event.type == KEYDOWN and event.key == K_SPACE):
                    return ai_diff
            elif number_pressed == 2:
                ai_diff = "Hard"
                if current_map == maps.map0:
                    image = images.load_image('map0.png')
                elif current_map == maps.map1:
                    image = images.load_image('map1.png')
                elif current_map == maps.map2:
                    image = images.load_image('map2.png')
                screen = pygame.display.set_mode(current_map.rect().size)
                screen_w, screen_h = pygame.display.get_surface().get_size()
                screen.blit(image, (0, 0))
                text1_font_size = font(25)
                text1_surface, text1_rect = \
                    text_objects("HARD", text1_font_size)
                text1_rect.center = ((screen_w/2), (screen_h/2) - 50)
                screen.blit(text1_surface, text1_rect)
                text2_font_size = font(13)
                text2_surface, text2_rect = text_objects\
                    ("SCROLL WITH ARROWS TO CHANGE DIFFICULTY"
                , text2_font_size)
                text2_rect.center = ((screen_w/2), ((screen_h/2) + 0))
                screen.blit(text2_surface, text2_rect)
                text3_font_size = font(15)
                text3_surface, text3_rect = text_objects \
                    ("PRESS SPACE SELECT DIFFICULTY", text3_font_size)
                text3_rect.center = ((screen_w/2), ((screen_h/2) + 50))
                screen.blit(text3_surface, text3_rect)
                pygame.display.update()
                clock.tick(15)
                if (event.type == KEYDOWN and event.key == K_SPACE):
                    return ai_diff

            if (event.type == KEYDOWN and event.key == K_RIGHT):
                if number_pressed == 2:
                    number_pressed = 0
                else:
                    number_pressed += 1
            elif (event.type == KEYDOWN and event.key == K_LEFT):
                if number_pressed == 0:
                    number_pressed = 2
                else:
                    number_pressed -= 1
            elif event.type == QUIT or (event.type == KEYDOWN and \
                 event.key == K_ESCAPE):
                pygame.quit()
                quit()
player_mode = choose_player_mode()


def choose_winning_condition():
    """ Screen for choosing game-mode. """
    number_pressed = 0
    selection = True
    while selection:
        for event in pygame.event.get():
            if number_pressed == 0:
                win_con = "time_limit"
                if current_map == maps.map0:
                    image = images.load_image('map0.png')
                elif current_map == maps.map1:
                    image = images.load_image('map1.png')
                elif current_map == maps.map2:
                    image = images.load_image('map2.png')
                screen = pygame.display.set_mode(current_map.rect().size)
                screen_w, screen_h = pygame.display.get_surface().get_size()
                screen.blit(image, (0, 0))
                text1_font_size = font(25)
                text1_surface, text1_rect = text_objects \
                    ("10 MIN TIME LIMIT", text1_font_size)
                text1_rect.center = ((screen_w/2), (screen_h/2) - 50)
                screen.blit(text1_surface, text1_rect)
                text2_font_size = font(13)
                text2_surface, text2_rect = text_objects \
                    ("SCROLL WITH ARROWS TO CHANGE WIN CONDITION", \
                        text2_font_size)
                text2_rect.center = ((screen_w/2), ((screen_h/2) + 0))
                screen.blit(text2_surface, text2_rect)
                text3_font_size = font(15)
                text3_surface, text3_rect = text_objects \
                    ("PRESS SPACE SELECT WIN CONDITION", text3_font_size)
                text3_rect.center = ((screen_w/2), ((screen_h/2) + 50))
                screen.blit(text3_surface, text3_rect)
                pygame.display.update()
                clock.tick(15)
                if (event.type == KEYDOWN and event.key == K_SPACE):
                    return win_con
            elif number_pressed == 1:
                win_con = "21_round_limit"
                if current_map == maps.map0:
                    image = images.load_image('map0.png')
                elif current_map == maps.map1:
                    image = images.load_image('map1.png')
                elif current_map == maps.map2:
                    image = images.load_image('map2.png')
                screen = pygame.display.set_mode(current_map.rect().size)
                screen_w, screen_h = pygame.display.get_surface().get_size()
                screen.blit(image, (0, 0))
                text1_font_size = font(25)
                text1_surface, text1_rect = text_objects \
                    ("21 ROUND LIMIT", text1_font_size)
                text1_rect.center = ((screen_w/2), (screen_h/2) - 50)
                screen.blit(text1_surface, text1_rect)
                text2_font_size = \
                    font(13)
                text2_surface, text2_rect = text_objects \
                    ("SCROLL WITH ARROWS TO CHANGE WIN CONDITION"
                , text2_font_size)
                text2_rect.center = ((screen_w/2), ((screen_h/2) + 0))
                screen.blit(text2_surface, text2_rect)
                text3_font_size = font(15)
                text3_surface, text3_rect = text_objects \
                    ("PRESS SPACE SELECT WIN CONDITION", text3_font_size)
                text3_rect.center = ((screen_w/2), ((screen_h/2) + 50))
                screen.blit(text3_surface, text3_rect)
                pygame.display.update()
                clock.tick(15)
                if (event.type == KEYDOWN and event.key == K_SPACE):
                    return win_con
            elif number_pressed == 2:
                win_con = "8_score_limit"
                if current_map == maps.map0:
                    image = images.load_image('map0.png')
                elif current_map == maps.map1:
                    image = images.load_image('map1.png')
                elif current_map == maps.map2:
                    image = images.load_image('map2.png')
                screen = pygame.display.set_mode(current_map.rect().size)
                screen_w, screen_h = pygame.display.get_surface().get_size()
                screen.blit(image, (0, 0))
                text1_font_size = font(25)
                text1_surface, text1_rect = text_objects \
                    ("8 MAX SCORE LIMIT", text1_font_size)
                text1_rect.center = ((screen_w/2), (screen_h/2) - 50)
                screen.blit(text1_surface, text1_rect)
                text2_font_size = font(13)
                text2_surface, text2_rect = text_objects \
                    ("SCROLL WITH ARROWS TO CHANGE WIN CONDITION", \
                        text2_font_size)
                text2_rect.center = ((screen_w/2), ((screen_h/2) + 0))
                screen.blit(text2_surface, text2_rect)
                text3_font_size = font(15)
                text3_surface, text3_rect = text_objects \
                    ("PRESS SPACE SELECT WIN CONDITION", text3_font_size)
                text3_rect.center = ((screen_w/2), ((screen_h/2) + 50))
                screen.blit(text3_surface, text3_rect)
                pygame.display.update()
                clock.tick(15)
                if (event.type == KEYDOWN and event.key == K_SPACE):
                    return win_con

            if (event.type == KEYDOWN and event.key == K_RIGHT):
                if number_pressed == 2:
                    number_pressed = 0
                else:
                    number_pressed += 1
            elif (event.type == KEYDOWN and event.key == K_LEFT):
                if number_pressed == 0:
                    number_pressed = 2
                else:
                    number_pressed -= 1
            elif event.type == QUIT or (event.type == KEYDOWN and \
                 event.key == K_ESCAPE):
                pygame.quit()
                quit()
winning_condition = choose_winning_condition()


def create_flag():
    """ Creating a flag for respective maps. """
    global flag
    flag = gameobjects.Flag(current_map.flag_position[0], \
         current_map.flag_position[1])
    game_objects_list.append(flag)


def create_bases_and_barriers():
    """ Creating bases for the tanks. """
    for i in range(0, len(current_map.start_positions)):
        pos = current_map.start_positions[i]
        base = gameobjects.GameVisibleObject \
            (pos[0], pos[1], images.bases[i])
        game_objects_list.append(base)

    barriers = space.static_body
    static_lines = [
        pymunk.Segment(barriers, \
            (0.0, 0.0), (0.0, current_map.height), 0.0),
        pymunk.Segment(barriers, \
            (0.0, 0.0), (current_map.width, 0.0), 0.0),
        pymunk.Segment(barriers, \
            (current_map.width, 0.0), (current_map.width, \
                current_map.height), 0.0),
        pymunk.Segment(barriers, \
            (0.0, current_map.height), (current_map.width,
            current_map.height), 0.0)
    ]
    for line in static_lines:
        line.elasticity = 1
        line.collision_type = 5
        line.parent = line
    space.add(static_lines)


def create_boxes():
    """ Creating boxes from the given pos in maps.py. """
    for x in range(0, current_map.width):
        for y in range(0,  current_map.height):
            # Get the type of boxes
            box_type = current_map.boxAt(x, y)
            # If the box type is not 0 (aka grass tile), create a box
            if(box_type != 0):
                # Create a "Box" using the box_type, \
                # aswell as the x,y coordinates,
                # and the pymunk space
                box = gameobjects.get_box_with_type(x, y, box_type, space)
                game_objects_list.append(box)


def create_tanks():
    """ Creating tanks and creating difficulty levels. """
    for i in range(0, len(current_map.start_positions)):
        # Get the starting position of the tank "i"
        pos = current_map.start_positions[i]
        # Create the tank, images.tanks contains the
        # image representing the tank
        tank = gameobjects.Tank(pos[0], \
            pos[1], pos[2], images.tanks[i], space)
        base = gameobjects.GameVisibleObject(pos[0], pos[1], images.bases[i])
        # Add the tank to the list of tanks
        tanks_list.append(tank)
        game_objects_list.append(base)
    temp = choose_ai_diff()
    if temp == "Easy" or temp == "easy":
        ai_power = 0
    elif temp == "Medium" or temp == "medium":
        ai_power = 0.3
    elif temp == "Hard" or temp == "hard":
        ai_power = 0.6

    if player_mode == "hot multiplayer":
        for tank in tanks_list[2:]:
            AI = ai.Ai(tank, game_objects_list, tanks_list, space, current_map)
            ai_list.append(AI)
            AI.unfair += ai_power
            tank.max_speed *= AI.unfair
            tank.ACCELERATION *= AI.unfair
            tank.FLAG_MAX_SPEED *= AI.unfair
    else:
        for tank in tanks_list[1:]:
            AI = ai.Ai(tank, game_objects_list, tanks_list, space, current_map)
            ai_list.append(AI)
            AI.unfair += ai_power
            tank.max_speed *= AI.unfair
            tank.ACCELERATION *= AI.unfair
            tank.FLAG_MAX_SPEED *= AI.unfair


def insert_generate_background():
    """ Inserting a background. """
    # -- Generate the background
    global background
    background = pygame.Surface(screen.get_size())

    #   Copy the grass tile all over the level area
    for x in range(0, current_map.width):
        for y in range(0,  current_map.height):
            # The call to the function "blit" will copy the image
            # contained in "images.grass" into the "background"
            # image at the coordinates given as the second argument
            background.blit(images.grass, \
                (x*images.TILE_SIZE, y*images.TILE_SIZE))


def remove_bullet(arb):
    if arb.parent not in bullet_list:
        pass
    else:
        bullet_list.remove(arb.parent)


def collision_bullet_tank(arb, space, data):
    """ Respawns the tank if hit 2 times with a bullet. """
    if not arb.shapes[1].parent.respawn_time:
        if arb.shapes[1].parent.hp > 1:
            arb.shapes[1].parent.hp -= 1
            space.remove(arb.shapes[0], arb.shapes[0].body)
            remove_bullet(arb.shapes[0])
            return False
        else:
            arb.shapes[1].parent.respawn_time = 100
            space.remove(arb.shapes[0], arb.shapes[0].body)
            remove_bullet(arb.shapes[0])
            for AI in ai_list:
                if AI.tank == arb.shapes[1].parent:
                    AI_list_index = ai_list.index(AI)
                    ai_list[AI_list_index] = ai.Ai(arb.shapes[1].parent, \
                        game_objects_list, tanks_list, space, current_map)

            arb.shapes[1].parent.flag = None
            arb.shapes[1].parent.body.position = \
                (arb.shapes[1].parent.x, arb.shapes[1].parent.y)
            arb.shapes[1].parent.body.angle = \
                math.radians(arb.shapes[1].parent.orientation)
            arb.shapes[1].parent.hp = gameobjects.Tank.HP
            arb.shapes[1].parent.max_speed = \
                arb.shapes[1].parent.original_max_speed
            if flag.is_on_tank:
                flag.is_on_tank = False
            pygame.mixer.Channel(0).play\
                (pygame.mixer.Sound('ctf/sound/tank_hit.wav'))
            return True
    else:
        space.remove(arb.shapes[0], arb.shapes[0].body)
        remove_bullet(arb.shapes[0])
        return False


def collision_bullet_box_destructable(arb, space, data):
    """ When a bullet hits a woodenbox it should break. """
    if arb.shapes[1].parent.hp > 1:
            arb.shapes[1].parent.hp -= 1
            space.remove(arb.shapes[0], arb.shapes[0].body)
            remove_bullet(arb.shapes[0])
    else:
        space.remove(arb.shapes[0], arb.shapes[0].body)
        remove_bullet(arb.shapes[0])
        space.remove(arb.shapes[1], arb.shapes[1].body)
        game_objects_list.remove(arb.shapes[1].parent)
    pygame.mixer.Channel(1).play(pygame.mixer.Sound('ctf/sound/tank_hit.wav'))
    return True


def collision_bullet_box_non_destructable(arb, space, data):
    """ When a bullet hits a non destructable object nothing should happen """
    space.remove(arb.shapes[0], arb.shapes[0].body)
    remove_bullet(arb.shapes[0])
    return True


def collision_bullet_wall(arb, space, data):
    """ When a bullet hits a wall nothing should happen """
    space.remove(arb.shapes[0], arb.shapes[0].body)
    remove_bullet(arb.shapes[0])
    return True


def restart_game():
    """ Resets all tanks and object when a tank takes the flag to base """
    global rond
    rond += 1
    if winning_condition == "8_score_limit":
        for count, tank in enumerate(tanks_list):
            count += 1
            if tank.score == 8:
                screen.fill(black)
                text_font_size = font(25)
                text_surface, text_rect = text_objects\
                    (f"Player {count} Wins with score: .\
                     {tank.score}", text_font_size)
                text_rect.center = ((screen_w/2), (screen_h/2) - (80))
                screen.blit(text_surface, text_rect)
                pygame.display.update()
                time.sleep(3)
                pygame.quit()
                quit()

    elif winning_condition == "21_round_limit":
        if rond == 20:
            temp = []
            for tank in tanks_list:
                temp.append(tank.score)
            max_value = max(temp)
            max_index = temp.index(max_value)
            screen.fill(black)
            text_font_size = font(25)
            text_surface, text_rect = text_objects\
                (f"Player {max_index} Wins with score: \
                    {max_value}", text_font_size)
            text_rect.center = ((screen_w/2), (screen_h/2) - (80))
            screen.blit(text_surface, text_rect)
            pygame.display.update()
            time.sleep(3)
            pygame.quit()
            quit()

    for tank in tanks_list:
        tank.body.position = (tank.x, tank.y)
        tank.body.angle = math.radians(tank.orientation)
        tank.flag = None
        tank.max_speed = tank.original_max_speed

    flag.x, flag.y = current_map.flag_position[0], current_map.flag_position[1]
    flag.orientation = 0
    flag.is_on_tank = False

    while len(list(filter(lambda obj: isinstance \
            (obj, gameobjects.Box), game_objects_list))) > 0:
        for obj in game_objects_list:
            if isinstance(obj, gameobjects.Box):
                space.remove(obj.shape)
                if obj.movable:
                    space.remove(obj.shape.body)
                game_objects_list.remove(obj)
    create_boxes()


def show_scoreboard():
    """ Showing a scoreboard when pressing tab. """
    for count, tank in enumerate(tanks_list):
        if current_map == maps.map2:
            temp1 = round(((pygame.time.get_ticks() - temp_time)/1000))
            temp2 = rond + 1
            count += 1
            text_font_size = font(25)
            text_font_size2 = font(17)
            text_surface, text_rect = text_objects \
                (f"Player {count}: {tank.score}", text_font_size)
            text_rect.center = ((screen_w/2), (screen_h/2) - (10 - (30*count)))
            text_surface1, text_rect1 = text_objects \
                (f"TIME: {temp1}", text_font_size2)
            text_rect1.center = ((screen_w/2 - 100), ((screen_h/2) - 30))
            text_surface2, text_rect2 = text_objects \
                (f"ROUND: {temp2}", text_font_size2)
            text_rect2.center = ((screen_w/2 + 100), ((screen_h/2) - 30))
            if winning_condition == "time_limit":
                text_surface3, text_rect3 = text_objects \
                    ("10 MIN MODE", text_font_size)
            elif winning_condition == "21_round_limit":
                text_surface3, text_rect3 = text_objects \
                    ("21 ROUND MODE", text_font_size)
            elif winning_condition == "8_score_limit":
                text_surface3, text_rect3 = text_objects \
                    ("21 ROUND MODE", text_font_size)
            text_rect3.center = ((screen_w/2), (screen_h/2) - (75))
            screen.blit(text_surface, text_rect)
            screen.blit(text_surface1, text_rect1)
            screen.blit(text_surface2, text_rect2)
            screen.blit(text_surface3, text_rect3)
        else:
            temp1 = round(((pygame.time.get_ticks() - temp_time)/1000))
            temp2 = rond + 1
            count += 1
            text_font_size = font(25)
            text_font_size2 = font(17)
            text_surface, text_rect = text_objects \
                (f"Player {count}: {tank.score}", text_font_size)
            text_rect.center = ((screen_w/2), (screen_h/2) - (80 - (30*count)))
            text_surface1, text_rect1 = text_objects \
                (f"TIME: {temp1}", text_font_size2)
            text_rect1.center = ((screen_w/2 - 100), ((screen_h/2) - 100))
            text_surface2, text_rect2 = text_objects \
                (f"ROUND: {temp2}", text_font_size2)
            text_rect2.center = ((screen_w/2 + 100), ((screen_h/2) - 100))
            if winning_condition == "time_limit":
                text_surface3, text_rect3 = text_objects \
                    ("10 MIN MODE", text_font_size)
            elif winning_condition == "21_round_limit":
                text_surface3, text_rect3 = text_objects \
                    ("21 ROUND MODE", text_font_size)
            elif winning_condition == "8_score_limit":
                text_surface3, text_rect3 = text_objects \
                    ("21 ROUND MODE", text_font_size)
            text_rect3.center = ((screen_w/2), (screen_h/2) - (150))
            screen.blit(text_surface, text_rect)
            screen.blit(text_surface1, text_rect1)
            screen.blit(text_surface2, text_rect2)
            screen.blit(text_surface3, text_rect3)
    pygame.display.update()
    time.sleep(0.5)


# Creates a background music
pygame.mixer.init()
pygame.mixer.music.load('ctf/sound/music.wav')
pygame.mixer.music.play(-1)


def movement(event):
    """ Creates a movement for the tanks pressing different keys """
    if player_mode == "hot multiplayer":
        # Check if we receive a QUIT event (for instance, if the user press the
        # close button of the wiendow) or if the user press the escape key.
        if event.type == KEYDOWN and event.key == K_UP:
            tanks_list[0].accelerate()
            moving_list[0] += 1
        if event.type == KEYDOWN and event.key == K_DOWN:
            tanks_list[0].decelerate()
            moving_list[0] -= 1
        if event.type == KEYDOWN and event.key == K_LEFT:
            tanks_list[0].turn_left()
            moving_list[1] += 1
        if event.type == KEYDOWN and event.key == K_RIGHT:
            tanks_list[0].turn_right()
            moving_list[1] -= 1
        if event.type == KEYUP:
            if event.key == K_DOWN:
                if moving_list[0] == 0:
                    tanks_list[0].accelerate()
                    moving_list[0] = 1
                else:
                    tanks_list[0].stop_moving()
                    moving_list[0] = 0

            if event.key == K_UP:
                if moving_list[0] == 0:
                    tanks_list[0].decelerate()
                    moving_list[0] = -1
                else:
                    tanks_list[0].stop_moving()
                    moving_list[0] = 0
            if event.key == K_RIGHT:
                if moving_list[1] == 0:
                    tanks_list[0].turn_left()
                    moving_list[1] = 1
                else:
                    tanks_list[0].stop_turning()
                    moving_list[1] = 0

            if event.key == K_LEFT:
                if moving_list[1] == 0:
                    tanks_list[0].turn_right()
                    moving_list[1] = -1
                else:
                    tanks_list[0].stop_turning()
                    moving_list[1] = 0
            elif event.key == K_SPACE:
                if not tanks_list[0].reload_time:
                    bullet_list.append(tanks_list[0].shoot(space))

        if event.type == KEYDOWN and event.key == K_w:
            tanks_list[1].accelerate()
            moving_list2[0] += 1
        if event.type == KEYDOWN and event.key == K_s:
            tanks_list[1].decelerate()
            moving_list2[0] -= 1
        if event.type == KEYDOWN and event.key == K_a:
            tanks_list[1].turn_left()
            moving_list2[1] += 1
        if event.type == KEYDOWN and event.key == K_d:
            tanks_list[1].turn_right()
            moving_list2[1] -= 1

        if event.type == KEYUP:
            if event.key == K_s:
                if moving_list2[0] == 0:
                    tanks_list[1].accelerate()
                    moving_list2[0] = 1
                else:
                    tanks_list[1].stop_moving()
                    moving_list2[0] = 0

            if event.key == K_w:
                if moving_list2[0] == 0:
                    tanks_list[1].decelerate()
                    moving_list2[0] = -1
                else:
                    tanks_list[1].stop_moving()
                    moving_list2[0] = 0
            if event.key == K_d:
                if moving_list2[1] == 0:
                    tanks_list[1].turn_left()
                    moving_list2[1] = 1
                else:
                    tanks_list[1].stop_turning()
                    moving_list2[1] = 0

            if event.key == K_a:
                if moving_list2[1] == 0:
                    tanks_list[1].turn_right()
                    moving_list2[1] = -1
                else:
                    tanks_list[1].stop_turning()
                    moving_list2[1] = 0
            elif event.key == K_LSHIFT:
                if not tanks_list[1].reload_time:
                    bullet_list.append(tanks_list[1].shoot(space))
    else:
        if event.type == KEYDOWN and event.key == K_UP:
            tanks_list[0].accelerate()
            moving_list[0] += 1
        if event.type == KEYDOWN and event.key == K_DOWN:
            tanks_list[0].decelerate()
            moving_list[0] -= 1
        if event.type == KEYDOWN and event.key == K_LEFT:
            tanks_list[0].turn_left()
            moving_list[1] += 1
        if event.type == KEYDOWN and event.key == K_RIGHT:
            tanks_list[0].turn_right()
            moving_list[1] -= 1
        if event.type == KEYUP:
            if event.key == K_DOWN:
                if moving_list[0] == 0:
                    tanks_list[0].accelerate()
                    moving_list[0] = 1
                else:
                    tanks_list[0].stop_moving()
                    moving_list[0] = 0

            if event.key == K_UP:
                if moving_list[0] == 0:
                    tanks_list[0].decelerate()
                    moving_list[0] = -1
                else:
                    tanks_list[0].stop_moving()
                    moving_list[0] = 0
            if event.key == K_RIGHT:
                if moving_list[1] == 0:
                    tanks_list[0].turn_left()
                    moving_list[1] = 1
                else:
                    tanks_list[0].stop_turning()
                    moving_list[1] = 0

            if event.key == K_LEFT:
                if moving_list[1] == 0:
                    tanks_list[0].turn_right()
                    moving_list[1] = -1
                else:
                    tanks_list[0].stop_turning()
                    moving_list[1] = 0
            elif event.key == K_SPACE:
                if not tanks_list[0].reload_time:
                    bullet_list.append(tanks_list[0].shoot(space))


# ----- Main Loop -----#
def main_loop():
    """ Everything loops and runs """
    insert_generate_background()
    create_bases_and_barriers()
    create_boxes()
    create_flag()
    create_tanks()
    # -- Control whether the game run
    skip_update = 0
    global temp_time
    temp_time = pygame.time.get_ticks()
    running = True

    #  Check collisions
    handler_tank = space.add_collision_handler(1, 2)
    handler_tank.pre_solve = collision_bullet_tank

    handler_box_destructable = space.add_collision_handler(1, 3)
    handler_box_destructable.pre_solve = collision_bullet_box_destructable

    handler_box_non_destructable = space.add_collision_handler(1, 4)
    handler_box_non_destructable.pre_solve = \
        collision_bullet_box_non_destructable

    handler_wall = space.add_collision_handler(1, 5)
    handler_wall.pre_solve = collision_bullet_wall

    while running:
        # -- Handle the events
        for event in pygame.event.get():
            movement(event)
            if event.type == QUIT or \
                    (event.type == KEYDOWN and event.key == K_ESCAPE):
                running = False

        for AI in ai_list:
            if AI.decide():
                if not AI.tank.reload_time:
                    pygame.mixer.Channel(3).play \
                    (pygame.mixer.Sound('ctf/sound/tank_shoot.wav'))
                    if AI.unfair == 1:
                        bullet_list.append(AI.tank.shoot(space))
                    else:
                        bullet = AI.tank.shoot(space)
                        bullet.max_speed *= AI.unfair
                        bullet_list.append(bullet)

        # -- Update physics
        if skip_update == 0:
            # Loop over all the game objects and update their speed in
            # function of their acceleration.
            for obj in game_objects_list:
                obj.update()
            for tank in tanks_list:
                tank.update()
            for bullet in bullet_list:
                bullet.update()
            skip_update = 2
        else:
            skip_update -= 1

        # Update the objects position

        space.step(1 / FRAMERATE)

        # Update object that depends on an other object position
        # (for instance a flag)
        for obj in game_objects_list:
            obj.post_update()

        for tank in tanks_list:
            tank.post_update()
            tank.try_grab_flag(flag)
            if tank.has_won():
                tank.score += 1
                restart_game()

        # -- Update Display

        # <INSERT DISPLAY BACKGROUND>
        screen.blit(background, (0, 0))
        # <INSERT DISPLAY OBJECTS>
        for obj in game_objects_list:
            obj.update_screen(screen)
        # <INSERT DISPLAY TANKS>
        for obj in tanks_list:
            obj.update_screen(screen)

        for bullet in bullet_list:
            bullet.update_screen(screen)

        # Redisplay the entire screen (see double buffer technique)
        pygame.display.flip()

        if pygame.key.get_pressed()[K_TAB] == 1:
            show_scoreboard()

        if winning_condition == "time_limit":
            if int(pygame.time.get_ticks()) >= 600000:
                print("hello")
                temp = []
                for tank in tanks_list:
                    temp.append(tank.score)
                max_value = max(temp)
                max_index = temp.index(max_value)
                text_font_size = font(25)
                text_surface, text_rect = text_objects\
                    (f"Player {max_index} Wins with score: {max_value}",
                    text_font_size)
                text_rect.center = ((screen_w/2), (screen_h/2) - (80))
                screen.blit(text_surface, text_rect)
                pygame.display.update()
                time.sleep(3)
                pygame.quit()
                quit()

        #   Control the game framerate
        clock.tick(FRAMERATE)


main_loop()
