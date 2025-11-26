import pygame
from pygame.locals import *
from time import *

clock = pygame.time.Clock()

pygame.init()
screen = pygame.display.set_mode((600, 600))
player_x = 200
player_y = 200
keys = [False, False, False, False] #Up, Left, Down, Right
player = pygame.image.load("rocket.png")
background = pygame.image.load("background.png")

while player_y < 600:
    screen.blit(background, (0, 0))
    screen.blit(player, (player_x, player_y))
    pygame.display.flip()
    for event in pygame.event.get():
        #If it is quit the game
        if event.type == QUIT:
            pygame.quit()
            exit()
        #check if any key is pressed
        if event.type == KEYDOWN:
            #check which button is pressed
            if event.key == K_UP:
                keys[0] = True
            elif event.key == K_LEFT:
                keys[1] = True
            elif event.key == K_DOWN:
                keys[2] = True
            elif event.key == K_RIGHT:
                keys[3] = True
            #check for key releases

        if event.type == KEYUP:
            if event.key == K_UP:
                keys[0] = False
            elif event.key == K_LEFT:
                keys[1] = False
            elif event.key == K_DOWN:
                keys[2] = False
            elif event.key == K_RIGHT:
                keys[3] = False

        #If the up key is pressed
        if keys[0]:
            if player_y > 0:
                player_y -= 7
        
        #If the down key is pressed
        elif keys[2]:
            if player_y < 536:
                player_y += 7
        
        #If the left key is pressed
        if keys[1]:
            if player_x > 0:
                player_x -= 7
        
        #If the right key is pressed
        elif keys[3]:
            if player_x < 536:
                player_x += 7

        #player += 5
        clock.tick(1080)
