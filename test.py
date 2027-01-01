import pygame as pg 
pg.init()
screen=pg.display.set_mode((800,600))
clock=pg.time.Clock()
x=100
running = True
speed=250
font = pg.font.Font(None,36)
while running:
    for event in pg.event.get():
        if event.type==pg.QUIT:
            running= False
    dt=clock.tick(60)/1000
    x+=speed*dt
    screen.fill((30,30,30))
    # lets get some fps
    fps_text=f"fps:{int(clock.get_fps())}"
    fps_surface=font.render(fps_text,True,(255,255,255))
    screen.blit(fps_surface,(10,10))
    pg.draw.rect(screen,(0,200,255),(int(x),250,50,50))
    pg.display.flip()
pg.quit()