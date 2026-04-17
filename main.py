import pygame
from pygame.locals import *
import random

pygame.init()

clock = pygame.time.Clock()
fps = 60

screen_width = 864
screen_height = 936

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Flappy Bird')

font = pygame.font.SysFont('Bauhaus 93', 60)

white = (255,255,255)

#define game variables
ground_scroll = 0
scroll_speed = 4
flying = False
game_over = False
pipe_gap = 150
pipe_frequency = 1500 #milliseconds
last_pipe = pygame.time.get_ticks() - pipe_frequency
score = 0
pass_pipe = False

#load images
bg = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Flappy Bird/images/background.png")
ground_img = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Flappy Bird/images/ground.png")
button_img = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Flappy Bird/images/restart.png")

class Bird(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.images = []
        self.index = 0
        self.counter = 0
        for num in range(0,4):
            image = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Flappy Bird/images/bird(num).png")
            self.images.append(image)
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [0,0]
        self.vel = 0
        self.clicked = False

    def update(self):
        if flying == True:
            #apply gravity
            self.vel += 0.5
            if self.vel > 8:
                self.vel = 8
            if self.rect.bottom < 768:
                self.rect.y += int(self.vel)

        if game_over  == False: 
            #jump
            # 0 is referring to the tupple for the left, middle and right button(0,0,0). The first 0 is '0' and the 2nd & 3rd are '1' & '2'
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                self.vel = -10
            if pygame.mouse.get_pressed()[0] == 0:
                self.clicked = False

            #Handle the animation:
            self.counter += 1
            flap_cooldown = 5

            if self.counter > flap_cooldown:
                self.counter = 0
                self.index += 1
                if self.index >= len(self.images):
                    self.index = 0
            self.image = self.images[self.index]

            self.image = pygame.transform.rotate(self.images[self.index], self.vel * -2)
            
        else:
            self.image = pygame.transform.rotate(self.images[self.index], -90)

            # if the angle (self.vel*2) is positive = rotates anticlockwise negative = rotates clockwise  


Class Pipe(pygame.sprite.Sprite):
    def__init__(self, x, y, position):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Flappy Bird/images/pipe.png")
        self.rect = self.image.get_rect()
        # position 1 is from the top, position -1 is from the bottom
        if position == 1:
            self.image = pygame.transfrom.flip(self.image, False, True)
            self.rect.bottomleft = [x,, y + int(pipe_gap / 2)]
        






bird_group = pygame.sprite.Group()

flappy = Bird(100, int(screen_height / 2))

bird_group.add(flappy)

    
run = True
while run:
    
     clock.tick(fps)(#FPS = frames per second)
         
    #draw the background
     screen.blit(bg, (0,0))
     
     bird_group.draw(screen):
     bird_group.update()

     #draw the ground
     screen.blit(ground_img, (ground_scroll,768))

     #check if the bird has hit the ground
     if flappy.rect.bottom > 768:
         game_over = True
         flying = False
     
     if game_over = False:
         #draw and scroll the ground
         ground_scroll -= scroll_speed
         if abs(ground_scroll) > 35: #abs = absolute and turns a negative number into a whole number eg. -35 = 35
             ground_scroll = 0

     for event in pygame.event.get():
             if event.type == pygame.QUIT:
                 run = false     
             if event.type == pygame.MOUSEBUTTONDOWN and flying == False and game_over == False:
                 flying = True          

     pygame.display.update()
    
pygame.quit()
