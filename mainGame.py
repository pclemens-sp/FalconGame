import pygame
from battle import Battle

# Initialize pygame
pygame.init()
clock = pygame.time.Clock()

# Create game window
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Game")

# Create a battle object
battle = Battle(WIDTH, HEIGHT)

# Player setup
player_x = WIDTH // 2
player_y = HEIGHT // 2
player_width = 20
player_height = 20
player_speed = 3

# World/Map setup
TILE_SIZE = 40
MAP_WIDTH = 50
MAP_HEIGHT = 50
world_x = 0
world_y = 0

# Battle/Encounter setup
encounter_chance = 0.5  # 1% chance per frame
battle_triggered = False
steps_taken = 0

# Game loop
running = True
while running:
    # Handle events (user input)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # Update game logic
    keys = pygame.key.get_pressed()

    # Only allow movement if NOT in battle
    if not battle.in_battle:
        if keys[pygame.K_LEFT]:
            player_x -= player_speed
        if keys[pygame.K_RIGHT]:
            player_x += player_speed
        if keys[pygame.K_UP]:
            player_y -= player_speed
        if keys[pygame.K_DOWN]:
            player_y += player_speed
        if steps_taken > 30:  # Every ~30 frames (half second)
                    steps_taken = 0
                    import random
                    if random.random() < encounter_chance:
                        battle_triggered = True
                        print("BATTLE TRIGGERED!")
                        # Call the start_battle method to create the battle
                        battle.start_battle()
                        battle_triggered = False



    # Track if player moved and check for random encounter
    if keys[pygame.K_LEFT] or keys[pygame.K_RIGHT] or keys[pygame.K_UP] or keys[pygame.K_DOWN]:
        steps_taken += 1

    # Keep player inside the map
    if player_x < 0:
        player_x = 0
    if player_x + player_width > MAP_WIDTH * TILE_SIZE:
        player_x = MAP_WIDTH * TILE_SIZE - player_width
    if player_y < 0:
        player_y = 0
    if player_y + player_height > MAP_HEIGHT * TILE_SIZE:
        player_y = MAP_HEIGHT * TILE_SIZE - player_height
        
    # Handle battle menu input if in battle
    if battle.in_battle:
        battle.handle_menu_input(keys, pygame.time.get_ticks())

    # Update camera to follow player
    world_x = player_x - (WIDTH // 2) + (player_width // 2)
    world_y = player_y - (HEIGHT // 2) + (player_height // 2)

    # Draw everything
    if battle.in_battle:
        # If we're in a battle, draw the battle screen
        battle.draw_battle(screen)
    else:
        # Otherwise, draw the overworld
        screen.fill((255, 255, 255))  # White background
        # Draw the grid
        for x in range(-1, WIDTH // TILE_SIZE + 2):
            for y in range(-1, HEIGHT // TILE_SIZE + 2):
                tile_x = x * TILE_SIZE - (world_x % TILE_SIZE)
                tile_y = y * TILE_SIZE - (world_y % TILE_SIZE)
                pygame.draw.rect(screen, (200,200,200), (tile_x, tile_y, TILE_SIZE, TILE_SIZE), 1)
        #Draw player
        pygame.draw.rect(screen, (0,0,255), (player_x - world_x, player_y - world_y, player_width, player_height)) 
        # Update display
        pygame.display.flip()  

    # Set frame limiter to 60FPS
    clock.tick(60) 

# End game loop
pygame.quit()