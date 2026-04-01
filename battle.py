# import pygame library
import pygame

# Create Battle class and setup variables for screen size in constructor
class Battle:
    def __init__(self, screen_width, screen_height):
        # Store the screen dimensions
        self.WIDTH = screen_width
        self.HEIGHT = screen_height
        
        # Flag to track if we're in a battle
        self.in_battle = False
        
        # Define party members on the right side of the screen
        self.party = [
            {"name": "Rogue", "x": screen_width - 120, "y":80, "width":40, "height": 40},
            {"name": "Mage", "x": screen_width - 120, "y":160, "width":40, "height": 40},
            {"name": "Knight", "x": screen_width - 120, "y":240, "width":40, "height": 40},
        ]
        
        # Start with empty enemies list
        self.enemies = []

        # Battle menu setup
        self.menu_options = ["Attack", "Magic", "Item", "Defend", "Flee"]
        self.selected_menu_index = 0 # Currently selected option (starts at "Attack")

        # Menu navigation delay
        self.last_menu_input_time = 0
        self.menu_input_delay = 200  # milliseconds (0.2 seconds)

        # Track previous key states for detecting key presses (not just holds)
        self.prev_keys = {}

    # This method creates random enemies when a battle starts
    def start_battle(self):
        """Start a new battle with random enemies (1-4)"""
        # Import random to get random numbers
        import random
        # Set battle flag to True
        self.in_battle = True
        # Get a random number between 1 and 4 for how many enemies
        num_enemies = random.randint(1, 4)
        # Clear the enemies list
        self.enemies = []
        # Create each enemy
        for i in range(num_enemies):
            # Make an enemy dictionary
            enemy={
                "name": f"Enemy {i+1}",
                "x": 50 + i * 80,
                "y": 100,
                "width": 40,
                "height": 40
            }
            # Add enemy to the list
            self.enemies.append(enemy)
        # Print message to console
        print(f"Battle started! {num_enemies} enemies spawned!")
        # Capture current key state so we don't trigger on already-held keys
        keys = pygame.key.get_pressed()
        self.prev_keys[pygame.K_UP] = keys[pygame.K_UP]
        self.prev_keys[pygame.K_DOWN] = keys[pygame.K_DOWN]


    # This method draws the battle screen
    def draw_battle(self, screen):
        """Draw the battle screen"""
        # Dark background for the battle
        screen.fill((30, 30, 60))
        # Draw enemies on the left side with red rectangles
        for enemy in self.enemies:
            pygame.draw.rect(screen, (255, 0, 0), (enemy["x"], enemy["y"], enemy["width"], enemy["height"]))
        # Draw party members on the right side with blue rectangles
        for member in self.party:
            pygame.draw.rect(screen, (0, 0, 255),(member["x"], member["y"], member["width"], member["height"]))
        # Draw menu frame at bottom
        menu_frame_y = self.HEIGHT - 120
        menu_frame_height = 120
        pygame.draw.rect(screen, (0, 0, 0), (0, menu_frame_y, self.WIDTH, menu_frame_height))  # Black background
        pygame.draw.rect(screen, (255, 255, 255), (0, menu_frame_y, self.WIDTH, menu_frame_height), 3)  # White border
        
        # Create font for menu
        font = pygame.font.Font(None, 20)
        
        # Draw menu options on the right side
        menu_start_x = self.WIDTH - 250
        menu_start_y = menu_frame_y + 15
        
        for i, option in enumerate(self.menu_options):
            # Position each option vertically
            y = menu_start_y + (i * 20)
            
            # Change text color based on selection
            if i == self.selected_menu_index:
                text_color = (255, 255, 0)  # Yellow for selected
                arrow = "→ "
            else:
                text_color = (255, 255, 255)  # White for unselected
                arrow = "  "
            
            # Render the text with arrow
            text_surface = font.render(f"{arrow}{option}", True, text_color)
            screen.blit(text_surface, (menu_start_x, y))
        
        # Draw enemy info on the left side
        enemy_info_y = menu_frame_y + 15
        for i, enemy in enumerate(self.enemies):
            text = f"{enemy['name']}"
            text_surface = font.render(text, True, (255, 255, 255))
            screen.blit(text_surface, (20, enemy_info_y + (i * 20)))

        # Update the display
        pygame.display.flip()

    def handle_menu_input(self, keys, current_time):
        """Handle arrow key input for menu navigation with key press detection"""
        # Check if enough time has passed since the last menu input
        if current_time - self.last_menu_input_time < self.menu_input_delay:
            return  # Not enough time has passed, ignore input
        
        # Detect UP key PRESS (not just hold)
        if keys[pygame.K_UP] and not self.prev_keys.get(pygame.K_UP, False):
            self.selected_menu_index -= 1
            if self.selected_menu_index < 0:
                self.selected_menu_index = len(self.menu_options) - 1
            self.last_menu_input_time = current_time
        
        # Detect DOWN key PRESS (not just hold)
        elif keys[pygame.K_DOWN] and not self.prev_keys.get(pygame.K_DOWN, False):
            self.selected_menu_index += 1
            if self.selected_menu_index >= len(self.menu_options):
                self.selected_menu_index = 0
            self.last_menu_input_time = current_time
        
        # Store current key states for next frame
        self.prev_keys[pygame.K_UP] = keys[pygame.K_UP]
        self.prev_keys[pygame.K_DOWN] = keys[pygame.K_DOWN]