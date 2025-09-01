import pygame
import random

# Initialize Pygame
pygame.init()

# Define colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Set up the game window
width, height = 1080, 720
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake Game")

# Load and resize images directly with pygame
try:
    snake_head_img = pygame.image.load("snake.png")
    apple_img = pygame.image.load("food.png")

    # Resize images
    snake_head_img = pygame.transform.scale(snake_head_img, (20, 20))
    apple_img = pygame.transform.scale(apple_img, (20, 20))

    print("Images loaded successfully.")
except Exception as e:
    print(f"Error loading images: {e}")
    pygame.quit()
    quit()

# Set the clock
clock = pygame.time.Clock()
snake_block = 20

# Define font
font_style = pygame.font.SysFont("bahnschrift", 25)
large_font = pygame.font.SysFont("bahnschrift", 45)

# Function to display score
def display_score(score):
    value = font_style.render("Your Score: " + str(score), True, BLACK)
    window.blit(value, [0, 0])

# Function to draw snake
def draw_snake(snake_list):
    for i, segment in enumerate(snake_list):
        if i == len(snake_list) - 1:  # Head
            window.blit(snake_head_img, (segment[0], segment[1]))
        else:  # Body
            pygame.draw.rect(window, BLACK, [segment[0], segment[1], snake_block, snake_block])

# Function to display messages
def message(msg, color, y_offset=0, size="small"):
    if size == "large":
        mesg = large_font.render(msg, True, color)
    else:
        mesg = font_style.render(msg, True, color)

    text_rect = mesg.get_rect(center=(width/2, height/2 + y_offset))
    window.blit(mesg, text_rect)

# Start screen for difficulty selection
def start_screen():
    choosing = True
    difficulty = None

    while choosing:
        window.fill(WHITE)
        message("Welcome to Snake Game", BLACK, -100, "large")
        message("Press E - Easy   M - Medium   H - Hard", RED, 0, "small")
        message("Press Q to Quit", BLACK, 60, "small")
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_e:
                    difficulty = 10
                    choosing = False
                elif event.key == pygame.K_m:
                    difficulty = 15
                    choosing = False
                elif event.key == pygame.K_h:
                    difficulty = 25
                    choosing = False
                elif event.key == pygame.K_q:
                    pygame.quit()
                    quit()

    return difficulty

# Main game loop
def game_loop(snake_speed):
    game_over = False
    game_close = False

    # Initial snake setup
    x1 = width / 2
    y1 = height / 2
    x1_change = 0
    y1_change = 0
    snake_list = []
    length_of_snake = 1

    # Food position
    foodx = round(random.randrange(0, width - snake_block) / snake_block) * snake_block
    foody = round(random.randrange(0, height - snake_block) / snake_block) * snake_block

    while not game_over:

        while game_close:  # Game over screen
            window.fill(WHITE)
            message("You Lost!", RED, -60, "large")
            message("Press C-Play Again or Q-Quit", BLACK, 0, "small")
            display_score(length_of_snake - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        # Restart with same difficulty
                        return True  

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x1_change == 0:
                    x1_change = -snake_block
                    y1_change = 0
                elif event.key == pygame.K_RIGHT and x1_change == 0:
                    x1_change = snake_block
                    y1_change = 0
                elif event.key == pygame.K_UP and y1_change == 0:
                    y1_change = -snake_block
                    x1_change = 0
                elif event.key == pygame.K_DOWN and y1_change == 0:
                    y1_change = snake_block
                    x1_change = 0

        # Check boundaries
        if x1 >= width or x1 < 0 or y1 >= height or y1 < 0:
            game_close = True

        # Update snake position
        x1 += x1_change
        y1 += y1_change

        # Draw background and food
        window.fill(WHITE)
        window.blit(apple_img, (foodx, foody))

        # Snake mechanics
        snake_head = [x1, y1]
        snake_list.append(snake_head)

        if len(snake_list) > length_of_snake:
            del snake_list[0]

        # Check collision with itself
        for block in snake_list[:-1]:
            if block == snake_head:
                game_close = True

        draw_snake(snake_list)
        display_score(length_of_snake - 1)

        pygame.display.update()

        # Check food collision
        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, width - snake_block) / snake_block) * snake_block
            foody = round(random.randrange(0, height - snake_block) / snake_block) * snake_block
            length_of_snake += 1

        clock.tick(snake_speed)

    pygame.quit()
    quit()

# Run game with restart loop
while True:
    difficulty = start_screen()
    restart = game_loop(difficulty)
    if not restart:
        break
