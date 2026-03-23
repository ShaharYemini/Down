from pygame import mixer
import pygame
from random import randint as ran
from os import chdir
from images_import import *
from time import sleep
#print("Import Done!")
pygame.init()

sound = False

if sound:
    mixer.init()


if sound:
    boom = mixer.Sound("sounds/boom.wav")
    fizz = mixer.Sound("sounds/lazer.wav")
    mixer.music.load("sounds/background-music.mp3")
    pygame.mixer.music.play(-1)
    boomChannel = mixer.Channel(1)
    fizzChannel = mixer.Channel(1)
    fizzChannel.set_volume(0.3)

def boomSound():
    if sound:
        boomChannel.play(boom)



def fizzSound():
    if sound:
        fizzChannel.play(fizz)




def font(s):
    return pygame.font.SysFont("comicsans", s)


STAT_FONT = font(50)
END_FONT = font(150)
BIG_FONT = font(215)
MID_FONT = font(135)
SMA_FONT = font(70)

f = open("high_score", "r")
high = f.readline()
sec = f.readline()
third = f.readline()


win_width = down.get_width()*4 + 120
win_height = down.get_height() * 4


win = pygame.display.set_mode((win_width, win_height))
pygame.display.set_caption("Down")
bg = pygame.transform.scale(bg, (win.get_width(), win.get_height()))

clock = pygame.time.Clock()

no_rects = False
score = 0
counter = 1
last = 0
life = 3
start = True
game = False
end = False

color_dict = {
    "gold": (255, 153, 51),
    "silver": (150, 150, 150),
    "bronze": (153, 76, 0),
    "blue": (0, 168, 255),
    "white": (255, 255, 255)
    
}


box_list = []


class Box:
    image = box_img
    
    def __init__(self, column):
        self.column = column
        self.x = (column - 1) * (box_img.get_width() + 70) + 40
        self.y = win_height
        level_add = 1 + (level - 1) / 5
        self.vel = (level_add * counter) ** 0.5
        self.checked = False
        boomSound()
    
    def draw(self):
        win.blit(self.image, (self.x, self.y))
        
    def move(self):
        if self.y <= -self.image.get_height():
            box_list.remove(self)
        self.y -= self.vel


button_list = []


class Button:
    
    def __init__(self, x, y, d_img, c_img, main_text, text_blink, text_alignment, task):
        self.x = x
        self.y = y
        self.default_img = d_img
        self.click_img = c_img
        self.main_text = main_text
        self.text = self.main_text
        self.text_blink = text_blink
        self.text_alignment = text_alignment
        self.task = task
        self.count = 0
        button_list.append(self)
    
    def draw(self):
        self.count += 1
        if self.is_mouse_on():
            img = self.click_img
        else:
            img = self.default_img
        win.blit(img, (self.x - img.get_width()/2, self.y - img.get_height()/2))
        text = SMA_FONT.render(self.text, True, color_dict["white"])

        align = 0
        if self.text_alignment == "l":
            align = - img.get_width()/5
        elif self.text_alignment == "c":
            align = -len(self.text) * 10
            
        if self.text_blink:
            if self.count % 30 >= 15:
                win.blit(text, (self.x + align, self.y - img.get_height()/14))
        else:
            win.blit(text, (self.x + align, self.y - img.get_height() / 14))
            
    def is_mouse_on(self):
        mouse = pygame.mouse.get_pos()
        first_x = self.x - self.default_img.get_width()/3
        second_x = self.x + self.default_img.get_width()/3
        first_y = self.y - self.default_img.get_height()/5
        second_y = self.y + self.default_img.get_height()/5
        if first_x <= mouse[0] <= second_x and first_y <= mouse[1] <= second_y:
            return True
        return False
    
    def do_what_do_you_have_to(self):
        global start, game, end, level
        if self.task == "quit":
            pygame.quit()
            quit()
        elif self.task == "level1":
            level = 1
            start = False
            game = True
        elif self.task == "level2":
            level = 3
            start = False
            game = True
        elif self.task == "level3":
            level = 5
            start = False
            game = True
        elif self.task == "level4":
            level = 7
            start = False
            game = True
        elif self.task == "level5":
            level = 9
            start = False
            game = True
        elif self.task == "level6":
            level = 11
            start = False
            game = True
        elif self.task == "c1":
            for button in button_list:
                button.text_blink = False
                button.text = button.main_text
            self.text = "I"
            self.text_blink = True
        elif self.task == "c2":
            for button in button_list:
                button.text_blink = False
                button.text = button.main_text
            self.text = "I"
            self.text_blink = True
        elif self.task == "c3":
            for button in button_list:
                button.text_blink = False
                button.text = button.main_text
            self.text = "I"
            self.text_blink = True
        elif self.task == "c4":
            for button in button_list:
                button.text_blink = False
                button.text = button.main_text
            self.text = "I"
            self.text_blink = True

            

Button(win_width - 150, 70, Red_Button, Purple_Button, "X", False, "c", "quit")
Button(200, 500, Green_Button, Purple_Button, "level 1", False, "l", "level1")
Button(200, 650, Blue_Button, Purple_Button, "level 2", False, "l", "level2")
Button(200, 800, Red_Button, Purple_Button, "level 3", False, "l", "level3")
Button(870, 500, Green_Button, Purple_Button, "level 4", False, "l", "level4")
Button(870, 650, Blue_Button, Purple_Button, "level 5", False, "l", "level5")
Button(870, 800, Red_Button, Purple_Button, "level 6", False, "l", "level6")
#Button(win_width - 150, 500, Green_Button, Purple_Button, "1st", False, "c", "c1")
#Button(win_width - 350, 560, Blue_Button, Purple_Button, "2nd", False, "c", "c2")
#Button(win_width - 150, 620, Red_Button, Purple_Button, "3rd", False, "c", "c3")
#Button(win_width - 350, 680, Purple_Button, Purple_Button, "4th", False, "c", "c4")


class Text:
    def __init__(self, font, write, y, x_limit, color, glide):
        self.color = color
        self.write = write
        self.font = font
        self.count = 1
        self.glide = glide
        if self.glide:
            self.x = win.get_width() - 50
        else:
            self.x = x_limit
        self.y = y
        self.x_limit = x_limit
        self.vel = 3
        self.label = self.font.render(self.write, 1, color_dict[self.color])
    
    def draw(self):
        if self.count < 90:
            if self.count % 30 >= 10:
                if self.glide:
                    win.blit(backscore, (self.x - 80, self.y - 200))
                win.blit(self.label, (self.x, self.y))
        else:
            if self.glide:
                win.blit(backscore, (self.x - 80, self.y - 200))
            win.blit(self.label, (self.x, self.y))
        self.count += 1

    def move(self):
        if self.glide:
            if self.x > self.x_limit - len(self.write) * 10:
                self.x -= self.vel
       
                
end_text = Text(END_FONT, "YOUR SCORE IS " + str(round(score)) + "!", 200, 200, "blue", True)
high_text = Text(BIG_FONT, high[0:-1], 450, 400, "gold", False)
sec_text = Text(MID_FONT, sec[0:-1], 590, 680, "silver", False)
third_text = Text(SMA_FONT, third, 680, 150, "bronze", False)


class Rect:
    def __init__(self, *args):
        global last
        while True:
            self.column = ran(1, 4)
            if self.column != last and self.column != no_rects:
                last = self.column
                break
        self.x = (self.column - 1) * (down.get_width() + 24) + 24
        self.y = -down.get_height()
        level_add = 1 + (level - 1) / 5
        self.vel = ((level_add * counter / 20) ** 0.8) / 2 if not args else ((level_add * counter / 20) ** 0.9) / 2
        self.max_vel = 0
        self.draw_count = 0
        self.img = down if not args else gold
        self.gold = args
        self.stat = True
        self.checked = False

    def draw(self):
        win.blit(self.img, (self.x, self.y))

        if self.stat:
            self.img = down if not self.gold else gold
        else:
            self.max_vel = self.vel
            self.vel = 0
            self.draw_count += 1
            for i in range(24):
                x = min((1 + 30/(counter ** 0.5)), 2)
                if self.draw_count > x * i:
                    self.img = End[24 - i] if not self.gold else goldlist[i]

    def move(self):
        self.y += self.vel

        
rect_list = []


def place():
    global high
    global sec
    global third
    high, sec, third = int(high), int(sec), int(third)

    if score >= third:
        if score >= sec:
            if score >= high:
                high, sec, third = round(score), high, sec
            else:
                sec, third = round(score), sec
        else:
            third = round(score)

    high, sec, third = str(high), str(sec), str(third)


text_list = [end_text, high_text, sec_text, third_text]


def draw():
    global text_list
    win.fill((0, 0, 0))

    if start:
        win.blit(down_empty, (0, -30))
        win.blit(startBG, ((win_width - startBG.get_width())/2, 420))
        for button in button_list:
            button.draw()
            
    elif game:
        win.blit(bg, (0,0))

        for rect in rect_list:
            rect.draw()
        for box in box_list:
            box.draw()

        score_label = STAT_FONT.render("Score: " + str(round(score)), True, (255, 255, 255))
        win.blit(score_label, (win.get_width() - score_label.get_width() - 15, 10))
        life_label = SMA_FONT.render(str(life), True, (255, 255, 255))
        win.blit(life_label, (120, 10))
        win.blit(heart, (160, 10))

    elif end:
        win.blit(Board, (0, 0))
        win.blit(first_img, (350, 560))
        win.blit(second_img, (630, 650))
        win.blit(third_img, (100, 740))
        for text in text_list:
            text.draw()

    win.blit(settings, (10,10))
    
        
def move():
    global text_list
    global score
    score += 1/3
    
    if end:
        for text in text_list:
            text.move()

    for rect in rect_list:
        rect.move()
    for box in box_list:
        box.move()


def over():
    if life == 0:
        global game
        game = False

        
def check():
    global score, counter, no_rects

    for rect in rect_list:
        x = min((1 + 30 / (counter ** 0.5)), 2)
        if rect.draw_count > x * 24:
            #score += rect.max_vel
            rect_list.remove(rect)
            if rect.gold:
                score += 500
            else:
                score += 50
        
        for box in box_list:
            if box.column == rect.column and box.y <= rect.y + rect.img.get_height() and rect.stat:
                rect.stat = False
                fizzSound()
                box_list.remove(box)
            if box.y < 0 and not box.checked:  # עונש על שליחת אגרופים סתם
                score = max(score-100, 0)
                box.checked = True
        
        if rect.y > win_height - down.get_height() + 20 and not rect.checked:
            if not rect.gold:
                global end, run, life
                life -= 1
                over()
            rect.checked = True
        if rect.y > win_height:
            rect_list.remove(rect)
            if rect.gold:
                no_rects = False


def events():
    global run
    keys = pygame.key.get_pressed()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if keys[pygame.K_7] or keys[pygame.K_1]:
            box_list.append(Box(1))
        elif keys[pygame.K_8] or keys[pygame.K_2]:
            box_list.append(Box(2))
        elif keys[pygame.K_9] or keys[pygame.K_3]:
            box_list.append(Box(3))
        elif keys[pygame.K_0] or keys[pygame.K_4]:
            box_list.append(Box(4))
        for button in button_list:
            if button.is_mouse_on():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    button.do_what_do_you_have_to()


def add_rects():
    global no_rects
    n = ran(30, 60)
    if counter % n == 0:
        rect_list.append(Rect())
    if counter % (n*7+1) == 0 and not no_rects:
        new = Rect(1)
        rect_list.append(new)
        no_rects = new.column


run = True
while run:
    clock.tick(30)
    counter += 1

    events()
    if not end:
        check()
    if not start:
        move()
    if game:
        add_rects()
    draw()

    pygame.display.update()


pygame.quit()
quit()
