import pygame

#End = [pygame.transform.scale(pygame.image.load("End1.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End2.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End3.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End4.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End5.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End6.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End7.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End8.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End9.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End10.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End11.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End12.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End13.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End14.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End15.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End16.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End17.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End18.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End19.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End20.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End21.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End22.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End23.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End24.png"), (240, 240)), pygame.transform.scale(pygame.image.load("End25.png"), (240, 240))]
End = [pygame.transform.scale(pygame.image.load(f"End{i}.png"), (240, 240)) for i in range(1,26)]

heart = pygame.image.load("heart.png")
heart = pygame.transform.scale(heart, (40,40))
settings = pygame.image.load("settings.png")
settings = pygame.transform.scale(settings, (80,80))
down_empty = pygame.image.load("Down_empty.png")
down_empty = pygame.transform.scale(down_empty, (1000, 1000))
startBG = pygame.image.load("startBG.png")

Red_Button = pygame.transform.scale(pygame.image.load("Red_Button.png"), (300, 300))
Blue_Button = pygame.transform.scale(pygame.image.load("Blue_Button.png"), (300, 300))
Green_Button = pygame.transform.scale(pygame.image.load("Green_Button.png"), (300, 300))
Purple_Button = pygame.transform.scale(pygame.image.load("Purple_Button.png"), (300, 300))

gold = pygame.image.load("gold.png")
gold = pygame.transform.scale(gold, (240, 240))
goldlist = [pygame.transform.rotozoom(gold, (360/25)/i, 240/(240+20*i)) for i in range(1,26)]
down = pygame.image.load("Down.png")
down = pygame.transform.scale(down, (240, 240))

first_img = pygame.transform.scale(pygame.image.load("first.png"), (200, 200))
second_img = pygame.transform.scale(pygame.image.load("second.png"), (180, 180))
third_img = pygame.transform.scale(pygame.image.load("third.png"), (150, 150))

backscore = pygame.transform.scale(pygame.image.load("BackScore.png"), (2000, 500))

Board = pygame.image.load("Board.png")
Board = pygame.transform.scale(Board, (1080, 1000))

box_img = pygame.transform.scale(pygame.image.load("Box.png"), (200, 200))

bg = pygame.image.load("bg.png")
bg = pygame.transform.scale(bg, (100, 100))
