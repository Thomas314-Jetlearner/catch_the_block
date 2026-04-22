import pygame
import random
import sys
 
pygame.init()
WIDTH = 600
HEIGHT = 700
 
SCREEN = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("catch the blocks")

GREEN = (0,255,0)
PURPLE = (128, 0, 140)
BLUE = (0,0,255)
BLACK = (0,0,0)
RED = (255,0,0)

CLOCK = pygame.time.Clock()
FONT = pygame.font.SysFont("arial", 30)

class gameobject:
    def __init__ (self, x, y,width,height,color):
        self.rect = pygame.Rect(x,y,width,height,color)
        self.color = color
         
        def draw(self,screen):
            pygame.draw.rect(screen, self.color, self.rect)

class player:
    def __init__ (self,score):
        self.score = score
          
        pygame.draw.rect(100,100,35,35,"purple")
            


        
            
