import pygame as py
py.init()

import random
import sys

BREEDTE, HOOGTE = 640, 360
screen = py.display.set_mode((BREEDTE, HOOGTE))
py.display.set_caption("Box Sizer")


clock = py.time.Clock()
#text
font = py.font.Font(None, 32)

user_text = ""
currently_choosing_size = True

#cubes
rec_size = 0

rec_1_x, rec_1_y = 0,0
rec_2_x, rec_2_y = 0,0

def Cube():
    
    #rec_1_x, rec_1_y = 60, 60
    #rec_2_x, rec_2_y = 30, 30

    #rec_1_x, rec_1_y = 160, 160
    #rec_2_x, rec_2_y = 0, 0

    #vierkant
    rec_1 = py.draw.rect(screen, (255,0,0), (rec_1_x, rec_1_y, rec_size, rec_size), 2)
    rec_2 = py.draw.rect(screen, (255,0,0), (rec_2_x, rec_2_y, rec_size, rec_size), 2)

    #boven line
    line_1 = py.draw.line(screen, (255,0,0), (rec_1_x, rec_1_y), (rec_2_x, rec_2_y), 2)
    line_2 = py.draw.line(screen, (255,0,0), (rec_1_x + rec_size, rec_1_y), (rec_2_x + rec_size, rec_2_y), 2)

    #onder line
    line_3 = py.draw.line(screen, (255,0,0), (rec_1_x, rec_1_y + rec_size), (rec_2_x, rec_2_y + rec_size), 2)
    line_4 = py.draw.line(screen, (255,0,0), (rec_1_x + rec_size, rec_1_y + rec_size), (rec_2_x + rec_size, rec_2_y + rec_size), 2)

playing = True
while playing:
    for event in py.event.get():
        if event.type == py.QUIT:
            playing = False
        if event.type == py.KEYDOWN:
            if event.key == py.K_F11:
                py.display.toggle_fullscreen()
            if event.key == py.K_r and not currently_choosing_size:
                screen.fill((0,0,0))
                currently_choosing_size = True
                user_text = ""
            if event.key == py.K_BACKSPACE and currently_choosing_size:
                user_text = user_text[:-1]
            elif event.key == py.K_SPACE and currently_choosing_size:
                rec_size = int(user_text)

                rec_1_x, rec_1_y = BREEDTE//2 - rec_size//2, HOOGTE//2 - rec_size//2
                rec_2_x, rec_2_y = BREEDTE//2 - 30 - rec_size//2, HOOGTE//2 + 30 - rec_size//2

                currently_choosing_size = False
            else:
                if event.unicode.isdigit():
                    user_text += event.unicode

    if currently_choosing_size:
        screen.fill((0,0,0))
        text_surface = font.render(user_text, True, (255,255,255))
        screen.blit(text_surface, (0,0))
    else:
        screen.fill((0,0,0))

        keys = py.key.get_pressed()
        if keys[py.K_w]:
            rec_1_y -= 1
            rec_2_y -= 1
        elif keys[py.K_s]:
            rec_1_y += 1
            rec_2_y += 1
        elif keys[py.K_a]:
            rec_1_x -= 1
            rec_2_x -= 1
        elif keys[py.K_d]:
            rec_1_x += 1
            rec_2_x += 1
        
        Cube()


    py.display.flip()
    clock.tick(60)
py.quit()