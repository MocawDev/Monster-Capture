import pygame as py
py.init()

BREEDTE, HOOGTE = 640, 360
screen = py.display.set_mode((BREEDTE, HOOGTE))
py.display.set_caption("Monster Capture")
icon = py.image.load("assets/images/Camera_Icon.png")
py.display.set_icon(icon)

#py.display.toggle_fullscreen()

clock = py.time.Clock()

#images
grass_image = py.image.load("assets/images/Grass.png").convert_alpha()
grass_size = 250
grass = py.transform.scale(grass_image, (grass_size, grass_size))

def Menu():
    Quit_Button_Width, Quit_Button_Height = 320, 180
    Quit_Button_X, Quit_Button_Y = (BREEDTE - Quit_Button_Width) //2, (HOOGTE - Quit_Button_Height) //2
    Quit_Button = py.draw.rect(screen, (5,5,5), (Quit_Button_X, Quit_Button_Y, Quit_Button_Width, Quit_Button_Height))


#Screen
Playing = True
while Playing:
    for event in py.event.get():
        if event.type == py.QUIT:
            Playing = False
        if event.type == py.KEYDOWN:
            if event.key == py.K_ESCAPE:
                escape = 1
                print(escape)
                Menu()
    
    #screen.blit(grass, (50, 50))

    py.display.flip()
    clock.tick(60)
py.quit()