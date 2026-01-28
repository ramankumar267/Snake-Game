import pygame
import random
import os

# Initialize Pygame
pygame.init()

# Colors
RED = (213, 50, 80)
BLUE = (50, 153, 213)
GREY = (211, 211, 211)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 102)

# Window Dimensions
WIN_WIDTH = 600
WIN_HEIGHT = 400
WINDOW = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
pygame.display.set_caption("Snake Game")

SNAKE_BLOCK = 10
CLOCK = pygame.time.Clock()

FONT_STYLE = pygame.font.SysFont("calibri", 25)
SCORE_FONT = pygame.font.SysFont("comicsansms", 30)

# --- High Score Logic ---
def get_high_score():
    if not os.path.exists("highscore.txt"):
        return 0
    try:
        with open("highscore.txt", "r") as f:
            content = f.read().strip()
            return int(content) if content else 0
    except ValueError:
        return 0

def save_high_score(score):
    with open("highscore.txt", "w") as f:
        f.write(str(score))

def display_score(score, high_score):
    value = SCORE_FONT.render(f"Score: {score}", True, RED)
    high_value = SCORE_FONT.render(f"High Score: {high_score}", True, BLUE)
    WINDOW.blit(value, [0, 0])
    WINDOW.blit(high_value, [0, 40])

def draw_snake(snake_block, snake_list):
    for x in snake_list:
        pygame.draw.rect(WINDOW, GREEN, [x[0], x[1], snake_block, snake_block])

def message(msg, color):
    mesg = FONT_STYLE.render(msg, True, color)
    WINDOW.blit(mesg, [WIN_WIDTH / 6, WIN_HEIGHT / 3])

def game_loop():
    snake_speed = 15
    game_over = False
    game_close = False

    x1 = WIN_WIDTH / 2
    y1 = WIN_HEIGHT / 2

    x1_change = 0
    y1_change = 0

    snake_List = []
    length_of_snake = 1
    
    high_score = get_high_score()

    foodx = round(random.randrange(0, WIN_WIDTH - SNAKE_BLOCK) / 10.0) * 10.0
    foody = round(random.randrange(0, WIN_HEIGHT - SNAKE_BLOCK) / 10.0) * 10.0

    while not game_over:

        while game_close:
            WINDOW.fill(GREY)
            current_score = length_of_snake - 1
            
            if current_score > high_score:
                high_score = current_score
                save_high_score(high_score)
                message("New High Score! P-Play Again or Q-Quit", BLUE)
            else:
                message("You lost! Press P-Play Again or Q-Quit", RED)
            
            display_score(current_score, high_score)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_p:
                        game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x1_change == 0:
                    x1_change = -SNAKE_BLOCK
                    y1_change = 0
                elif event.key == pygame.K_RIGHT and x1_change == 0:
                    x1_change = SNAKE_BLOCK
                    y1_change = 0
                elif event.key == pygame.K_UP and y1_change == 0:
                    y1_change = -SNAKE_BLOCK
                    x1_change = 0
                elif event.key == pygame.K_DOWN and y1_change == 0:
                    y1_change = SNAKE_BLOCK
                    x1_change = 0

        # Boundary collision
        if x1 >= WIN_WIDTH or x1 < 0 or y1 >= WIN_HEIGHT or y1 < 0:
            game_close = True
            
        x1 += x1_change
        y1 += y1_change
        WINDOW.fill(GREY)
        
        pygame.draw.rect(WINDOW, YELLOW, [foodx, foody, SNAKE_BLOCK, SNAKE_BLOCK])
        
        snake_Head = [x1, y1]
        snake_List.append(snake_Head)
        
        if len(snake_List) > length_of_snake:
            del snake_List[0]

        # Self collision
        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True

        draw_snake(SNAKE_BLOCK, snake_List)
        display_score(length_of_snake - 1, high_score)

        pygame.display.update()

        # Eating food
        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, WIN_WIDTH - SNAKE_BLOCK) / 10.0) * 10.0
            foody = round(random.randrange(0, WIN_HEIGHT - SNAKE_BLOCK) / 10.0) * 10.0
            length_of_snake += 1
            snake_speed += 1 

        CLOCK.tick(snake_speed)

    pygame.quit()
    quit()

if __name__ == "__main__":
    game_loop()


    #isko run karne ke liye vs code terminal py -3.12 main.py
    #py -3.12 main.py