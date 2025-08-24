import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Sprite Movement Game")

# Colors
BACKGROUND = (30, 30, 50)
PLAYER_COLOR = (65, 105, 225)  # Royal blue
OTHER_SPRITE_COLOR = (220, 20, 60)  # Crimson red
TEXT_COLOR = (220, 220, 220)

# Player sprite properties
player_size = 50
player_x = SCREEN_WIDTH // 4
player_y = SCREEN_HEIGHT // 2
player_speed = 5

# Other sprite properties
other_sprite_size = 60
other_sprite_x = 3 * SCREEN_WIDTH // 4
other_sprite_y = SCREEN_HEIGHT // 2

# Font for instructions
font = pygame.font.SysFont(None, 24)

# Game loop
clock = pygame.time.Clock()
running = True

while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
    
    # Handle continuous key presses for movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < SCREEN_WIDTH - player_size:
        player_x += player_speed
    if keys[pygame.K_UP] and player_y > 0:
        player_y -= player_speed
    if keys[pygame.K_DOWN] and player_y < SCREEN_HEIGHT - player_size:
        player_y += player_speed
    
    # Clear the screen
    screen.fill(BACKGROUND)
    
    # Draw the sprites
    pygame.draw.rect(screen, PLAYER_COLOR, (player_x, player_y, player_size, player_size))
    pygame.draw.rect(screen, OTHER_SPRITE_COLOR, (other_sprite_x, other_sprite_y, other_sprite_size, other_sprite_size))
    
    # Draw a border around the player sprite
    pygame.draw.rect(screen, (255, 255, 255), (player_x, player_y, player_size, player_size), 2)
    
    # Draw instructions
    instructions = [
        "Use arrow keys to move the blue sprite",
        "Press ESC to quit",
        "Try to avoid the red sprite!"
    ]
    
    for i, text in enumerate(instructions):
        text_surface = font.render(text, True, TEXT_COLOR)
        screen.blit(text_surface, (20, 20 + i * 30))
    
    # Draw a subtle grid background
    for x in range(0, SCREEN_WIDTH, 40):
        pygame.draw.line(screen, (40, 40, 60), (x, 0), (x, SCREEN_HEIGHT), 1)
    for y in range(0, SCREEN_HEIGHT, 40):
        pygame.draw.line(screen, (40, 40, 60), (0, y), (SCREEN_WIDTH, y), 1)
    
    # Update the display
    pygame.display.flip()
    
    # Cap the frame rate
    clock.tick(60)

# Quit Pygame
pygame.quit()
sys.exit() 