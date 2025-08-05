import pygame
import sys

# Initialize pygame
pygame.init()
clock = pygame.time.Clock()

# Set up display
WIDTH, HEIGHT = 640, 360
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
SCREEN_WIDTH, SCREEN_HEIGHT = screen.get_size()
game_surface = pygame.Surface((WIDTH, HEIGHT))
scale_x = SCREEN_WIDTH / WIDTH
scale_y = SCREEN_HEIGHT / HEIGHT




def get_scaled_mous_pos():
    raw_x, raw_y = pygame.mouse.get_pos()
    scaled_x = raw_x / scale_x
    scaled_y = raw_y / scale_y
    return (scaled_x, scaled_y)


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

# Buttons
buttons = [
    {"rect": pygame.Rect(20, 50, 120, 20), "text": "New Game"},
    {"rect": pygame.Rect(20, 100, 120, 20), "text": "Open Game"},
    {"rect": pygame.Rect(20, 150, 120, 20), "text": "Quit"}
]
selected_index = 0

def draw_text(text, font, color, surface, x, y):
    text_obj = font.render(text, True, color)
    text_rect = text_obj.get_rect(center=(x, y))
    surface.blit(text_obj, text_rect)

# Scene 1 Assets
slave_trader_images = [
    pygame.image.load("assets/images/characters/slave_trader/slave_trader_standing1.png"),
    pygame.image.load("assets/images/characters/slave_trader/slave_trader_standing2.png"),
    pygame.image.load("assets/images/characters/slave_trader/slave_trader_standing3.png"),
    pygame.image.load("assets/images/characters/slave_trader/slave_trader_standing4.png"),
    pygame.image.load("assets/images/characters/slave_trader/slave_trader_standing5.png")
]

whinius_standing = pygame.image.load("assets/images/characters/whinius/whinius.png").convert_alpha()
whinius_current = whinius_standing

whinius_walk_images = [
    pygame.image.load("assets/images/characters/whinius/whinius_walk3.png").convert_alpha(),
    pygame.image.load("assets/images/characters/whinius/whinius_walk4.png").convert_alpha(),
    pygame.image.load("assets/images/characters/whinius/whinius_walk5.png").convert_alpha(),
    pygame.image.load("assets/images/characters/whinius/whinius_walk6.png").convert_alpha()
]

whinius_walk_right_images = [
    pygame.image.load("assets/images/characters/whinius/whinius_walkright1.png"),
    pygame.image.load("assets/images/characters/whinius/whinius_walkright2.png"),
    pygame.image.load("assets/images/characters/whinius/whinius_walkright3.png"),
    pygame.image.load("assets/images/characters/whinius/whinius_walkright4.png")
]

boulder_img = pygame.image.load("assets/images/objects/boulder.png").convert_alpha()
chain_link_img = pygame.image.load("assets/images/objects/chain_link.png").convert_alpha()
key_img = pygame.image.load("assets/images/objects/key.png").convert_alpha()

# Scene 1 Positions
boulder_pos = (250, 260)
chain_anchor_pos = (boulder_pos[0] - 20, boulder_pos[1] + 15)
whinius_scene1_pos = [500, 180]
slave_trader_scene1_pos = [460, 270]
key_pos = [450, 280]

# Animation
walk_frame = 0
walk_frame_delay = 15
walk_frame_counter = 0
facing_direction = "right"

# Other
popup_menu_active = False
popup_menu_position = (0, 0)
popup_target_object = None
popup_buttons = []
inventory = []

# Bounds
LEFT_BOUND, RIGHT_BOUND = 140, 400
TOP_BOUND, BOTTOM_BOUND = 229, 229
MOVE_SPEED = 2

def calculate_chain_positions(start_pos, end_pos, link_count):
    positions = []
    x_step = (end_pos[0] - start_pos[0]) / (link_count + 1)
    y_fixed = start_pos[1]
    for i in range(1, link_count + 1):
        x = start_pos[0] + i * x_step
        positions.append((x, y_fixed))
    return positions

def distance(pos1, pos2):
    return ((pos1[0] - pos2[0]) ** 2 + (pos1[1] - pos2[1]) ** 2) ** 0.5

class SlaveTrader:
    def __init__(self, x, y, images):
        self.images = images
        self.current_frame = 0
        self.animation_timer = 0
        self.animation_speed = 100
        self.position = (x, y)
        self.rect = self.images[0].get_rect(center=self.position)

    def update(self, dt):
        self.animation_timer += dt
        if self.animation_timer >= self.animation_speed:
            self.animation_timer = 0
            self.current_frame = (self.current_frame + 1) % len(self.images)

    # Update the rect so collision is accurate after animation
        self.rect = self.images[self.current_frame].get_rect(center=self.position)


    def draw(self, surface):
        surface.blit(self.images[self.current_frame], self.rect)


# Pop up menu Key
def handle_popup_selection(action):
    global key_pos, inventory, popup_target_object
    if popup_target_object == "Key":
        if action == "Look at":
            print("It's a key.")
        elif action == "Pick up":
            inventory.append("Key")
            key_pos = (-100, -100)
        elif action == "Use":
            print("Use it for what?")
    elif popup_target_object == "Slave Trader":
        if action == "Talk":
            print("hi")
        elif action == "Look at":
            print("he looks used")
        elif action == "Push":
            print("I would love to, but I can't reach him")
        elif action == "Give":
            print("Give him what")
            
def open_slave_trader_menu(pos):
    global popup_menu_active, popup_menu_position, popup_buttons, popup_target_object
    popup_menu_active = True
    popup_menu_position = pos
    popup_target_object = "Slave Trader"
    
    popup_buttons = [
        {"rect": pygame.Rect(pos[0], pos[1], 80, 20), "text": "Talk"},
        {"rect": pygame.Rect(pos[0], pos[1] + 25, 80, 20), "text": "Look at"},
        {"rect": pygame.Rect(pos[0], pos[1] + 50, 80, 20), "text": "Give"},
        {"rect": pygame.Rect(pos[0], pos[1] + 75, 80, 20), "text": "Push"}
    ]

def scene_one():
    global walk_frame, walk_frame_counter, walk_frame_delay, facing_direction
    global popup_menu_active, popup_menu_position, popup_target_object, popup_buttons
    global whinius_current

    slave_trader = SlaveTrader(slave_trader_scene1_pos[0], slave_trader_scene1_pos[1], slave_trader_images)
    running = True
    while running:
        game_surface.blit(scene_1, (0,0))
        
        boulder_rect = boulder_img.get_rect(center=boulder_pos)
        game_surface.blit(boulder_img, boulder_rect)
        
        slave_trader.draw(game_surface)
        
        key_rect = key_img.get_rect(center=key_pos)
        game_surface.blit(key_img, key_rect)
        
        chain_positions = calculate_chain_positions(chain_anchor_pos, whinius_scene1_pos, 15)
        for pos in chain_positions:
            link_rect = chain_link_img.get_rect(center=pos)
            game_surface.blit(chain_link_img, link_rect)
            
        whinius_rect = whinius_current.get_rect(center=(whinius_scene1_pos[0], whinius_scene1_pos[1]))
        game_surface.blit(whinius_current, whinius_rect)
        
        scaled_game_surface = pygame.transform.scale(game_surface, (SCREEN_WIDTH, SCREEN_HEIGHT))
        screen.blit(scaled_game_surface, (0, 0))
        dt = clock.tick(60)
        slave_trader.update(dt)
        key_pos[0] = slave_trader.rect.centerx + 10
        key_pos[1] = slave_trader.rect.centery + 5

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            whinius_scene1_pos[0] -= MOVE_SPEED
            facing_direction = "left"
        if keys[pygame.K_RIGHT]:
            whinius_scene1_pos[0] += MOVE_SPEED
            facing_direction = "right"
        if keys[pygame.K_UP]:
            whinius_scene1_pos[1] -= MOVE_SPEED
        if keys[pygame.K_DOWN]:
            whinius_scene1_pos[1] += MOVE_SPEED

        whinius_scene1_pos[0] = max(LEFT_BOUND, min(RIGHT_BOUND, whinius_scene1_pos[0]))
        whinius_scene1_pos[1] = max(TOP_BOUND, min(BOTTOM_BOUND, whinius_scene1_pos[1]))


        if keys[pygame.K_LEFT] or keys[pygame.K_RIGHT]:
            walk_frame_counter += 1
            if facing_direction == "right":
                current_walk_images = whinius_walk_right_images
            else:
                current_walk_images = whinius_walk_images
            if walk_frame_counter >= walk_frame_delay:
                walk_frame = (walk_frame + 1) % len(current_walk_images)
                walk_frame_counter = 0
            whinius_current = current_walk_images[walk_frame]
        else:
            whinius_current = whinius_standing

        

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                scaled_mouse_pos = (event.pos[0] / scale_x, event.pos[1] / scale_y)

                if popup_menu_active:
                    for button in popup_buttons:
                        if button["rect"].collidepoint(event.pos):
                            handle_popup_selection(button["text"])
                            popup_menu_active = False
                            break

                elif slave_trader.rect.collidepoint(scaled_mouse_pos):
                    open_slave_trader_menu(event.pos)

                else:
                    inflated_key_rect = key_rect.inflate(20, 20)
                    if inflated_key_rect.collidepoint(scaled_mouse_pos):
                        popup_menu_active = True
                        popup_menu_position = event.pos
                        popup_target_object = "Key"
                        popup_buttons = [
                            {"rect": pygame.Rect(event.pos[0], event.pos[1], 80, 20), "text": "Look at"},
                            {"rect": pygame.Rect(event.pos[0], event.pos[1] + 25, 80, 20), "text": "Pick up"},
                            {"rect": pygame.Rect(event.pos[0], event.pos[1] + 50, 80, 20), "text": "Use"}
                        ]

        # ✅ Draw popup menu every frame (moved outside event block)
        if popup_menu_active:
            for button in popup_buttons:
                
                
                pygame.draw.rect(game_surface, BLUE, button["rect"])
                draw_text(button["text"], font, WHITE, game_surface, button["rect"].centerx, button["rect"].centery)


        pygame.display.update()

def handle_menu_selection(index):
    if index == 0:
        pygame.mixer.music.stop()
        scene_one()
    elif index == 1:
        pass  # Open Game not implemented
    elif index == 2:
        pygame.quit()
        sys.exit()

# Sounds
pygame.mixer.music.load("assets/sounds/background/main_menu/main_menu_background_music.mp3")
slave_trader_greeting = pygame.mixer.Sound("assets/sounds/voices/slave_trader/slave_trader.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

def main_menu():
    global selected_index
    while True:
        screen.blit(title_screen, (0, 0))
        draw_text("When in Rome", font, RED, screen, WIDTH // 2, 20)

        for i, button in enumerate(buttons):
            color = YELLOW if i == selected_index else BLUE
            pygame.draw.rect(screen, color, button["rect"])
            draw_text(button["text"], font, BLACK, screen, button["rect"].centerx, button["rect"].centery)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                for i, button in enumerate(buttons):
                    if button["rect"].collidepoint(event.pos):
                        handle_menu_selection(i)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_DOWN:
                    selected_index = (selected_index + 1) % len(buttons)
                if event.key == pygame.K_UP:
                    selected_index = (selected_index - 1) % len(buttons)
                if event.key == pygame.K_RETURN:
                    handle_menu_selection(selected_index)

        pygame.display.update()


# Main menu
main_menu()

