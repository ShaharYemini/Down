import os
import pygame
import math
from pygame import mixer
from random import random


pygame.init()

sound = True

if sound:
    mixer.init()

# ── Paths ─────────────────────────────────────────────────────────────────
BASE       = os.path.dirname(os.path.abspath(__file__))
IMGS       = os.path.join(BASE, "imgs")
SCORE_FILE = os.path.join(BASE, "high_score")

# ── Image helpers ──────────────────────────────────────────────────────────
def load(name):
    return pygame.image.load(os.path.join(IMGS, name)).convert_alpha()

def load_scaled(name, w, h):
    return pygame.transform.scale(load(name), (w, h))

# ── Window sizing ──────────────────────────────────────────────────────────
# Design resolution matches the original game's natural dimensions.
NATURAL_W = 1080
NATURAL_H = 1000

info    = pygame.display.Info()
MARGIN  = 60                         # leave room for the OS taskbar
scale_f = min(
    (info.current_w - MARGIN) / NATURAL_W,
    (info.current_h - MARGIN) / NATURAL_H,
    1.0,                             # never upscale beyond original
)

win_width  = int(NATURAL_W * scale_f)
win_height = int(NATURAL_H * scale_f)

win = pygame.display.set_mode((win_width, win_height))
pygame.display.set_caption("Down")


def sp(px):
    """Convert a design-space pixel value to window-space."""
    return int(px * scale_f)

def scale(surf, design_w, design_h):
    """Scale a surface from design-pixel dimensions to window-pixel dimensions."""
    return pygame.transform.scale(surf, (sp(design_w), sp(design_h)))


# ── Images (original sizes from images_import.py, then scaled) ────────────

# Gameplay tiles
down    = scale(load("Down.png"),  240, 240)
gold    = scale(load("gold.png"),  240, 240)
box_img = scale(load("Box.png"),   200, 200)

# Backgrounds / full-screen boards
bg         = pygame.transform.scale(load("bg.png"),         (win_width, win_height))
Board      = pygame.transform.scale(load("Board.png"),      (win_width, win_height))
down_empty = pygame.transform.scale(load("Down_empty.png"), (win_width, win_height))

# startBG has its own natural size — scale proportionally
_startBG_raw = load("startBG.png")
startBG = pygame.transform.scale(
    _startBG_raw,
    (sp(_startBG_raw.get_width()), sp(_startBG_raw.get_height()))
)

# HUD elements
heart     = scale(load("heart.png"),    60,   60)
settings  = scale(load("settings.png"), 80,   80)
backscore = scale(load("BackScore.png"), 1700, 430)

# Podium medal images
first_img  = scale(load("first.png"),  200, 200)
second_img = scale(load("second.png"), 180, 180)
third_img  = scale(load("third.png"),  150, 150)

# Buttons (300×300 in design space)
Red_Button    = scale(load("Red_Button.png"),    300, 300)
Blue_Button   = scale(load("Blue_Button.png"),   300, 300)
Green_Button  = scale(load("Green_Button.png"),  300, 300)
Purple_Button = scale(load("Purple_Button.png"), 300, 300)

# Destruction animation: End1.png … End25.png
End = [scale(load(f"End{i}.png"), 240, 240) for i in range(1, 26)]

# Gold spin animation — generated via rotozoom (same formula as original).
# We use the unscaled 240×240 source so rotation maths stay clean,
# then bake scale_f into the zoom parameter so frames land at window size.
_gold_src = load_scaled("gold.png", 240, 240)
goldlist = [
    pygame.transform.rotozoom(
        _gold_src,
        (360 / 25) / i,                      # rotation angle (degrees)
        scale_f * 240 / (240 + 20 * i)        # zoom: shrinks + applies scale_f
    )
    for i in range(1, 26)
]


# ── Sounds ─────────────────────────────────────────────────────────────────
if sound:
    SOUNDS = os.path.join(BASE, "sounds")
    boom = mixer.Sound(os.path.join(SOUNDS, "boom.wav"))
    laser = mixer.Sound(os.path.join(SOUNDS, "laser.wav"))
    mixer.music.load(os.path.join(SOUNDS, "background-music.mp3"))
    pygame.mixer.music.play(-1)
    boomChannel = mixer.Channel(1)
    laserChannel = mixer.Channel(2)   # BUG FIX: was Channel(1) — same as boom
    boomChannel.set_volume(1)


def boomSound():
    if sound:
        boomChannel.play(boom)


def laserSound():
    if sound:
        laserChannel.play(laser)


# ── Fonts ──────────────────────────────────────────────────────────────────
def make_font(size):
    return pygame.font.SysFont("comicsans", max(8, sp(size)))

STAT_FONT = make_font(50)
END_FONT  = make_font(90)
BIG_FONT  = make_font(150)
MID_FONT  = make_font(100)
SMA_FONT  = make_font(80)
BTN_FONT = make_font(60)


# ── High-score persistence ─────────────────────────────────────────────────
def load_scores():
    """Returns ('0','0','0') on first run when the file doesn't exist."""
    try:
        with open(SCORE_FILE, "r") as f:
            lines = f.read().splitlines()
        while len(lines) < 3:
            lines.append("0")
        return lines[0], lines[1], lines[2]
    except FileNotFoundError:
        return "0", "0", "0"


def save_scores():
    with open(SCORE_FILE, "w") as f:
        f.write(high  + "\n")
        f.write(sec   + "\n")
        f.write(third + "\n")


high, sec, third = load_scores()


# ── Palette ────────────────────────────────────────────────────────────────
color_dict = {
    "gold":   (255, 153,  51),
    "silver": (150, 150, 150),
    "bronze": (153,  76,   0),
    "blue":   (  0, 168, 255),
    "white":  (255, 255, 255),
}


# ── Game-state globals ─────────────────────────────────────────────────────
clock    = pygame.time.Clock()
score    = 0
counter  = 1
life     = 3
start    = True
game     = False
end      = False
level    = 1
no_rects = False   # False = no gold rect active; int = column it occupies

box_list    = []
rect_list   = []
button_list = []
text_list   = []


# ═══════════════════════════════════════════════════════════════════════════
#  Classes
# ═══════════════════════════════════════════════════════════════════════════

class Box:
    """A punch the player fires upward in one of the four columns."""
    image = box_img

    def __init__(self, column):
        self.column  = column
        self.x       = column * (box_img.get_width() + sp(70)) + sp(40)
        self.y       = win_height
        level_add    = 1 + (level - 1) / 13
        self.vel     = int((level_add * counter) ** 0.5)
        self.checked = False
        boomSound()

    def draw(self):
        win.blit(self.image, (self.x, self.y))

    def move(self):
        self.y -= self.vel
        # BUG FIX: guard against removing an item that's already gone
        if self.y <= -self.image.get_height() and self in box_list:
            box_list.remove(self) 


class Button:
    def __init__(self, x, y, d_img, c_img, main_text, text_blink, text_alignment, task):
        self.x              = x
        self.y              = y
        self.default_img    = d_img
        self.click_img      = c_img
        self.main_text      = main_text
        self.text           = main_text
        self.text_blink     = text_blink
        self.text_alignment = text_alignment
        self.task           = task
        self.count          = 0
        button_list.append(self)

    def draw(self):
        self.count += 1
        img = self.click_img if self.is_mouse_on() else self.default_img
        win.blit(img, (self.x - img.get_width() // 2,
                       self.y - img.get_height() // 2))

        label = BTN_FONT.render(self.text, True, color_dict["white"])
        align = 0
        if self.text_alignment == "l":
            align = -img.get_width() // 4
        elif self.text_alignment == "c":
            align = -len(self.text) * sp(10)

        if (not self.text_blink) or (self.count % 30 >= 15):
            win.blit(label, (self.x + align, self.y - img.get_height() // 6))

    def is_mouse_on(self):
        mx, my = pygame.mouse.get_pos()
        hw = self.default_img.get_width()  // 3
        hh = self.default_img.get_height() // 5
        return (self.x - hw <= mx <= self.x + hw and
                self.y - hh <= my <= self.y + hh)

    def do_what_do_you_have_to(self):
        global start, game, end, level
        level_map = {
            "level1":  1, "level2":  3, "level3":  5,
            "level4":  7, "level5":  9, "level6": 11,
        }
        if self.task == "quit":
            pygame.quit()
        elif self.task in level_map:
            level = level_map[self.task]
            start = False
            game  = True
        elif self.task in ("c1", "c2", "c3", "c4"):
            for btn in button_list:
                btn.text_blink = False
                btn.text = btn.main_text
            self.text       = "I"
            self.text_blink = True


# Buttons — positions given in design space, scaled via sp()
Button(win_width - sp(150), sp(70),  Red_Button,    Purple_Button, "X",       False, "c", "quit")
Button(sp(200),             sp(500), Green_Button,  Purple_Button, "level 1", False, "l", "level1")
Button(sp(200),             sp(650), Blue_Button,   Purple_Button, "level 2", False, "l", "level2")
Button(sp(200),             sp(800), Red_Button,    Purple_Button, "level 3", False, "l", "level3")
Button(sp(870),             sp(500), Green_Button,  Purple_Button, "level 4", False, "l", "level4")
Button(sp(870),             sp(650), Blue_Button,   Purple_Button, "level 5", False, "l", "level5")
Button(sp(870),             sp(800), Red_Button,    Purple_Button, "level 6", False, "l", "level6")


class Text:
    def __init__(self, f, write, y, x_limit, color, glide):
        self.font    = f
        self.write   = write
        self.y       = y
        self.x_limit = x_limit
        self.color   = color
        self.glide   = glide
        self.count   = 1
        self.vel     = max(1, sp(3))
        self.x       = win_width - sp(50) if glide else x_limit
        self.label   = f.render(write, True, color_dict[color])

    def draw(self):
        # Blink for the first 90 frames, then stay visible
        visible = (self.count >= 90) or (self.count % 30 >= 10)
        if visible:
            if self.glide:
                win.blit(backscore,
                         (self.x - sp(80), self.y - sp(160)))
            win.blit(self.label, (self.x, self.y))
        self.count += 1

    def move(self):
        if self.glide and self.x > self.x_limit - len(self.write) * sp(10):
            self.x -= self.vel


def make_end_texts():
    # BUG FIX: was built at startup when score == 0; now called at game-over.
    return [
        Text(END_FONT, f"YOUR SCORE IS {round(score)}!", sp(200), sp(200), "blue",   True),
        Text(BIG_FONT, high,  sp(400), sp(270), "gold",   False),
        Text(MID_FONT, sec,   sp(550), sp(610), "silver", False),
        Text(SMA_FONT, third, sp(640), sp(80), "bronze", False),
    ]


class Rect:
    """A falling target the player must destroy by sending a Box into it."""
    s = []
    def __init__(self, gold_rect=False):
        self.column     = self.choose_column()
        self.x          = self.column * (down.get_width() + sp(24)) + sp(24) + int(random() * 10 - 5)
        self.y          = -down.get_height()
        level_add       = 1 + (level - 1) / 5
        base            = level_add * counter / 20
        self.vel        = int(base ** 0.6) / 2 if not gold_rect else (base ** 0.9) / 2
        self.max_vel    = 0
        self.draw_count = 0
        self.img        = gold if gold_rect else down
        self.gold       = gold_rect
        self.stat       = True    # True = falling; False = hit, animating
        self.checked    = False   # True = bottom collision already handled

    def draw(self):
        win.blit(self.img, (self.x, self.y))
        if self.stat:
            self.img = gold if self.gold else down
        else:
            if self.max_vel == 0:
                self.max_vel = self.vel
            self.vel = 0
            self.draw_count += 1
            x = min(1 + 30 / (counter ** 0.5), 2)
            for i in range(24):
                if self.draw_count > x * i:
                    self.img = End[24 - i] if not self.gold else goldlist[i]

    def move(self):
        self.y += self.vel
        
    def choose_column(self):
        recent = [r.column for r in rect_list[-2:]]
        weights = [1, 1, 1, 1]

        for col in recent:
            weights[int(col)] *= 0.5

        if recent:
            weights[int(recent[-1])] *= 0.2

        if no_rects is not None:
            weights[int(no_rects)] = 0

        total = sum(weights)

        if total == 0:
            weights = [1, 1, 1, 1]
            total = 4

        r = random() * total

        acc = 0
        for i, w in enumerate(weights):
            acc += w
            if r <= acc:
                return i


# ═══════════════════════════════════════════════════════════════════════════
#  Game logic
# ═══════════════════════════════════════════════════════════════════════════

def place():
    """Update the top-3 leaderboard with the current score."""
    global high, sec, third
    h, s, t = int(high), int(sec), int(third)
    r = round(score)
    if r >= h:
        h, s, t = r, h, s
    elif r >= s:
        s, t = r, s
    elif r >= t:
        t = r
    high, sec, third = str(h), str(s), str(t)


def game_over():
    # BUG FIX: original over() only set game=False but never set end=True,
    # so the end screen was completely unreachable.
    global game, end, text_list
    game = False
    end  = True
    place()
    save_scores()
    text_list = make_end_texts()


def draw_frame():
    win.fill((0, 0, 0))

    if start:
        win.blit(down_empty, (0, 0))
        win.blit(startBG, ((win_width - startBG.get_width()) // 2, sp(420)))
        for btn in button_list:
            btn.draw()

    elif game:
        win.blit(bg, (0, 0))
        for rect in rect_list:
            rect.draw()
        for box in box_list:
            box.draw()

        score_label = STAT_FONT.render(f"Score: {round(score)}", True, (255, 255, 255))
        win.blit(score_label, (win_width - score_label.get_width() - 15, 10))
        life_label = STAT_FONT.render(str(life), True, (255, 255, 255))
        win.blit(life_label, (sp(120), 10))
        win.blit(heart, (sp(160), 10))

    elif end:
        win.blit(Board, (0, 0))
        win.blit(first_img,  (sp(350), sp(560)))
        win.blit(second_img, (sp(630), sp(650)))
        win.blit(third_img,  (sp(100), sp(740)))
        for text in text_list:
            text.draw()

    win.blit(settings, (10, 10))


def move_all():
    global score
    if not end:
        score += 1 / 3

    if end:
        for text in text_list:
            text.move()

    for rect in rect_list:
        rect.move()
    for box in box_list:
        box.move()


def check():
    global score, no_rects, life

    # BUG FIX: iterate over copies so removal inside the loop is safe
    for rect in list(rect_list):
        x = min(1 + 30 / (counter ** 0.5), 2)

        # Animation finished → award points and retire the rect
        if rect.draw_count > x * 24:
            if rect in rect_list:
                rect_list.remove(rect)
            score += 500 if rect.gold else 50
            continue   # don't run further checks on a removed rect

        # Check each box against this rect
        for box in list(box_list):
            # Box reaches the rect's row → hit!
            if (box.column == rect.column
                    and box.y <= rect.y + rect.img.get_height()
                    and rect.stat):
                rect.stat = False
                laserSound()
                if box in box_list:
                    box_list.remove(box)

            # Box flew past the top without hitting anything → penalty
            if box.y < 0 and not box.checked:
                score = max(score - 100, 0)
                box.checked = True

        # Rect reached the bottom — trigger life loss once
        if rect.y > win_height - down.get_height() + sp(20) and not rect.checked:
            rect.checked = True
            if not rect.gold:
                life -= 1
                if life == 0:
                    game_over()

        # Rect fully off screen
        if rect.y > win_height:
            if rect in rect_list:
                rect_list.remove(rect)
            if rect.gold:
                no_rects = False


def events():
    global run, score
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        # BUG FIX: KEYDOWN fires once per press; original key.get_pressed()
        # fired every frame the key was held (~30 boxes/second per key).
        # Also guard so boxes can't be thrown before the game starts.
        if event.type == pygame.KEYDOWN and game:
            if event.key in (pygame.K_1, pygame.K_7):
                box_list.append(Box(0))
            elif event.key in (pygame.K_2, pygame.K_8):
                box_list.append(Box(1))
            elif event.key in (pygame.K_3, pygame.K_9):
                box_list.append(Box(2))
            elif event.key in (pygame.K_4, pygame.K_0):
                box_list.append(Box(3))

        if event.type == pygame.MOUSEBUTTONDOWN:
            for btn in button_list:
                if btn.is_mouse_on():
                    btn.do_what_do_you_have_to()


def add_rects():
    global no_rects

    t = counter

    # Difficulty scaling (controls total amount, not clustering)
    difficulty = 1 + level * 0.1 + t / (4000 - 200 * level)

    # Base spawn rate (THIS controls how many enemies you actually get)
    base_rate = 0.01 * difficulty   # tune this

    # Wave for clustering (centered around 1)
    wave = (
        math.sin(t * 0.05) +
        0.5 * math.sin(t * 0.013 + 2) +
        0.25 * math.sin(t * 0.002)
    )

    # Normalize to ~[-1, 1]
    wave /= 1.75

    # Turn into multiplier around 1
    modifier = 1 + wave * 1.5   # cluster strength

    spawn_chance = base_rate * modifier

    if random() < spawn_chance:
        rect_list.append(Rect())

    # Gold rect (unchanged idea)
    if t % int(220 / difficulty + 40) == 0 and not no_rects:
        new = Rect(gold_rect=True)
        rect_list.append(new)
        no_rects = new.column


# ═══════════════════════════════════════════════════════════════════════════
#  Main loop
# ═══════════════════════════════════════════════════════════════════════════
run = True
while run:
    clock.tick(30)
    counter += 1

    events()
    if not end:
        check()
    if not start:
        move_all()
    if game:
        add_rects()
    draw_frame()

    pygame.display.update()

pygame.quit()
