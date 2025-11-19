import pygame
from pygame.locals import *
from time import *

pygame.init()
screen = pygame.display.set_mode((800, 600))
player_x = 200
player_y = 200
keys = [False, False, False, False] #Left, Right, Up, Down
player = pygame.image.load("rocket.png")
background = pygame.image.load("background.png")

while player_y > 600:
    screen.blit(background, (0, 0))
    screen.blit(player, (player_x, player_y))
    pygame.display.flip()

