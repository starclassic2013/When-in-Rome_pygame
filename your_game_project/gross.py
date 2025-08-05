import pygame
import sys

# Initialize pygame
pygame.init()

# Set up display
WIDTH, HEIGHT = 640, 360
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# Fonts
font = pygame.font.SysFont("comicsans", 24)

# Backgrounds
title_screen = pygame.image.load("assets/images/backgrounds/title_screen.png")
scene_1 = pygame.image.load("assets/images/backgrounds/scene_1.png")

# Button setup
buttons = [
    {"rect": pygame.Rect(20, 50, 120, 20), "text": "New Game"},
    {"rect": pygame.Rect(20, 100, 120, 20), "text": "Open Game"},
    {"rect": pygame.Rect(20, 150, 120, 20), "text": "Quit"}]

selected_index = 0  # which button is highlighted


def draw_text(text, font, color, surface, x, y):
    text_obj = font.render(text, True, color)
    text_rect = text_obj.get_rect(center=(x, y))
    surface.blit(text_obj, text_rect)


# Scene one characters
whinius_standing = pygame.image.load("assets/images/characters/whinius/whinius.png").convert_alpha()

# Scene one objects
boulder_img = pygame.image.load("assets/images/objects/boulder.png").convert_alpha()
chain_link_img = pygame.image.load
