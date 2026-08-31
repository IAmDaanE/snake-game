import pygame
import random

WINDOW_WIDTH = 600
WINDOW_HEIGHT = 630

pygame.init()
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()

input_buffer = []
score = 0
highscore = 0
cell_size = 30
cell_row_amount = int(WINDOW_WIDTH / cell_size)
head_pos = [10, 10]
game_speed = 2
cell_start_progress = 50
cell_progress = cell_start_progress
direction = 0 # 0 = top, 1 = right, 2 = bottom, 3 = left
current_snake = [[head_pos[0], head_pos[1] + 1], [head_pos[0], head_pos[1] + 2], head_pos]
game_over = False
progress_ratio = cell_start_progress / cell_progress
big_font = pygame.font.SysFont("ocraextended", 50)
medium_font = pygame.font.SysFont("ocraextended", 30)
small_font = pygame.font.SysFont("ocraextended", 19)
play_again_rect = pygame.Rect(WINDOW_WIDTH / 2 - 200 / 2, 330, 200, 70)
tail_frozen = False
apple_pos = (0,0)

background_color = (255,255,255)
line_color = (0,0,0)
snake_color = (0,0,150)
apple_color = (255,0,0)

def fill_cell(x, y):
    pygame.draw.rect(screen, snake_color, (x * cell_size, y * cell_size, cell_size + 1, cell_size + 1))

def get_snake_darkness():
    return

def reset():
    global score, game_over, head_pos, current_snake, input_buffer, tail_frozen, cell_progress, direction
    score = 0
    game_over = False
    head_pos = [10, 10]
    current_snake = [[head_pos[0], head_pos[1] + 1], [head_pos[0], head_pos[1] + 2], head_pos]
    input_buffer = []
    tail_frozen = False
    cell_progress = cell_start_progress
    direction = 0
    spawn_apple()

def check_highscore():
    global score, highscore
    if score > highscore:
        highscore = score

def spawn_apple():
    global apple_pos
    x = random.randint(0, cell_row_amount - 1)
    y = random.randint(0, cell_row_amount - 1)
    while [x, y] in current_snake:
        x = random.randint(0, cell_row_amount - 1)
        y = random.randint(0, cell_row_amount - 1)
    apple_pos = [x, y]

spawn_apple()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if not game_over:
            if event.type == pygame.KEYDOWN and len(input_buffer) < 2:
                if event.key == pygame.K_UP and direction != 2:
                    input_buffer.append(0)
                elif event.key == pygame.K_RIGHT and direction != 3:
                    input_buffer.append(1)
                elif event.key == pygame.K_DOWN and direction != 0:
                    input_buffer.append(2)
                elif event.key == pygame.K_LEFT and direction != 1:
                    input_buffer.append(3)
        else:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if play_again_rect.collidepoint(event.pos):
                    reset()

    if not game_over:
        if cell_progress != game_speed:
            cell_progress -= game_speed
        else:
            if len(input_buffer) > 0:
                direction = input_buffer[0]
                input_buffer.pop(0)
            cell_progress = cell_start_progress
            if direction == 0:
                if head_pos[1] == 0:
                    game_over = True
                    check_highscore()
                elif [head_pos[0], head_pos[1] - 1] in current_snake:
                    game_over = True
                    check_highscore()
                elif [head_pos[0], head_pos[1] - 1] == apple_pos:
                    tail_frozen = True
                    score += 1
                    spawn_apple()
                    current_snake.append([head_pos[0], head_pos[1] - 1])
                    head_pos = [head_pos[0], head_pos[1] - 1]
                else:
                    current_snake.append([head_pos[0], head_pos[1] - 1])
                    head_pos = [head_pos[0], head_pos[1] - 1]
                    tail_frozen = False
                    current_snake.pop(0)
            if direction == 1:
                if head_pos[0] == cell_row_amount:
                    game_over = True
                    check_highscore()
                elif [head_pos[0] + 1, head_pos[1]] in current_snake:
                    game_over = True
                    check_highscore()
                elif [head_pos[0] + 1, head_pos[1]] == apple_pos:
                    score += 1
                    current_snake.append([head_pos[0] + 1, head_pos[1]])
                    head_pos = [head_pos[0] + 1, head_pos[1]]
                    tail_frozen = True
                    spawn_apple()
                else:
                    current_snake.append([head_pos[0] + 1, head_pos[1]])
                    head_pos = [head_pos[0] + 1, head_pos[1]]
                    tail_frozen = False
                    current_snake.pop(0)
            if direction == 2:
                if head_pos[1] == cell_row_amount - 1:
                    game_over = True
                    check_highscore()
                elif [head_pos[0], head_pos[1] + 1] in current_snake:
                    game_over = True
                    check_highscore()
                elif [head_pos[0], head_pos[1] + 1] == apple_pos:
                    tail_frozen = True
                    score += 1
                    current_snake.append([head_pos[0], head_pos[1] + 1])
                    head_pos = [head_pos[0], head_pos[1] + 1]
                    spawn_apple()
                else:
                    current_snake.append([head_pos[0], head_pos[1] + 1])
                    head_pos = [head_pos[0], head_pos[1] + 1]
                    tail_frozen = False
                    current_snake.pop(0)
            if direction == 3:
                if head_pos[0] == 0:
                    game_over = True
                    check_highscore()
                elif [head_pos[0] - 1, head_pos[1]] in current_snake:
                    game_over = True
                    check_highscore()
                elif [head_pos[0] - 1, head_pos[1]] == apple_pos:
                    tail_frozen = True
                    current_snake.append([head_pos[0] - 1, head_pos[1]])
                    head_pos = [head_pos[0] - 1, head_pos[1]]
                    score += 1
                    spawn_apple()
                else:
                    current_snake.append([head_pos[0] - 1, head_pos[1]])
                    head_pos = [head_pos[0] - 1, head_pos[1]]
                    tail_frozen = False
                    current_snake.pop(0)

    progress_ratio = cell_progress / cell_start_progress

    if True: # displaying
        if not game_over:
            screen.fill(background_color)
            
            score_text = small_font.render(f"Score: {score:>3} | Highscore: {highscore:>3}", True, (0, 0, 0))
            screen.blit(score_text, (WINDOW_WIDTH / 2 - score_text.get_width() / 2, WINDOW_HEIGHT - 5 - score_text.get_height()))

            pygame.draw.rect(screen, apple_color, (apple_pos[0] * cell_size, apple_pos[1] * cell_size, cell_size, cell_size))

            for i in range(cell_row_amount):
                pygame.draw.rect(screen, line_color, (i * cell_size, 0, 1, WINDOW_HEIGHT - cell_size))
            pygame.draw.rect(screen, line_color, (WINDOW_WIDTH - 1, 0, 1, WINDOW_HEIGHT - cell_size))
            for i in range(cell_row_amount):
                pygame.draw.rect(screen, line_color, (0, (i + 1) * cell_size, WINDOW_WIDTH, 1))
            pygame.draw.rect(screen, line_color, (0, 0, WINDOW_WIDTH, 1))

            for i, cell in enumerate(current_snake):
                if i == len(current_snake) - 1:
                    if direction == 0:
                        pygame.draw.rect(screen, snake_color, (cell[0] * cell_size, cell[1] * cell_size + cell_size * progress_ratio, cell_size, cell_size))
                    elif direction == 1:
                        pygame.draw.rect(screen, snake_color, (cell[0] * cell_size - cell_size * progress_ratio, cell[1] * cell_size, cell_size, cell_size))
                    elif direction == 2:
                        pygame.draw.rect(screen, snake_color, (cell[0] * cell_size, cell[1] * cell_size - cell_size * progress_ratio, cell_size, cell_size))
                    elif direction == 3:
                        pygame.draw.rect(screen, snake_color, (cell[0] * cell_size + cell_size * progress_ratio, cell[1] * cell_size, cell_size, cell_size))
                elif i == 0:
                    if tail_frozen:
                        pygame.draw.rect(screen, snake_color, (cell[0] * cell_size, cell[1] * cell_size, cell_size, cell_size))
                    else:
                        if current_snake[1][1] > current_snake[0][1]:  # bottom
                            pygame.draw.rect(screen, snake_color, (cell[0] * cell_size, (cell[1] * cell_size + (1 - progress_ratio) * cell_size), cell_size, cell_size))
                        elif current_snake[1][1] < current_snake[0][1]: # top
                            pygame.draw.rect(screen, snake_color, (cell[0] * cell_size, (cell[1] * cell_size), cell_size, cell_size * progress_ratio))
                        elif current_snake[1][0] > current_snake[0][0]: # right
                            pygame.draw.rect(screen, snake_color, ((cell[0] * cell_size + (1 - progress_ratio) * cell_size), cell[1] * cell_size, cell_size, cell_size))          
                        else:                                           # left
                            pygame.draw.rect(screen, snake_color, ((cell[0] * cell_size - (1 - progress_ratio) * cell_size), cell[1] * cell_size, cell_size, cell_size))
                else:
                    fill_cell(cell[0], cell[1])

        else:
            screen.fill((255,255,255))
            game_over_text = big_font.render("GAME OVER", True, (200, 0, 0))
            screen.blit(game_over_text, (WINDOW_WIDTH / 2 - game_over_text.get_width() / 2, 200))
            score_text = medium_font.render(f"Score: {score} | Highscore: {highscore}", True, (0, 0, 0))
            screen.blit(score_text, (WINDOW_WIDTH / 2 - score_text.get_width() / 2, 270))
            pygame.draw.rect(screen, (0, 0, 0), play_again_rect, border_radius=4)
            play_again_text = medium_font.render("Play Again", True, (255, 255, 255))
            screen.blit(play_again_text, (WINDOW_WIDTH / 2 - play_again_text.get_width() / 2, play_again_rect.y + (play_again_rect.height - play_again_text.get_height()) / 2))

        pygame.display.update()

    clock.tick(60)