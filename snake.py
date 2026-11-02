import pygame
import random

WINDOW_WIDTH = 600
WINDOW_HEIGHT = 630

pygame.init()
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SCALED | pygame.RESIZABLE)
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()

input_buffer = []
score = 0
highscore = 0
cell_size = 30
cell_row_amount = int(WINDOW_WIDTH / cell_size)
head_pos = [10, 10]
game_speed = 4
cell_start_progress = 48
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

previous_tail = None 

background_color = (255,255,255)
line_color = (0,0,0)
snake_color = (0,0,150)
apple_color = (255,0,0)

def fill_cell(x, y):
    pygame.draw.rect(screen, snake_color, (x * cell_size, y * cell_size, cell_size, cell_size))

def reset():
    global score, game_over, head_pos, current_snake, input_buffer, tail_frozen, cell_progress, direction, previous_tail
    score = 0
    game_over = False
    head_pos = [10, 10]
    current_snake = [[head_pos[0], head_pos[1] + 1], [head_pos[0], head_pos[1] + 2], head_pos]
    input_buffer = []
    tail_frozen = False
    cell_progress = cell_start_progress
    direction = 0
    previous_tail = None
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
    clock.tick(60)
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
            
            next_x, next_y = head_pos[0], head_pos[1]
            if direction == 0: next_y -= 1
            elif direction == 1: next_x += 1
            elif direction == 2: next_y += 1
            elif direction == 3: next_x -= 1

            if next_x < 0 or next_x >= cell_row_amount or next_y < 0 or next_y >= cell_row_amount:
                game_over = True
                check_highscore()
            elif [next_x, next_y] in current_snake[:-1]:
                game_over = True
                check_highscore()
            elif [next_x, next_y] == apple_pos:
                tail_frozen = True
                score += 1
                current_snake.append([next_x, next_y])
                head_pos = [next_x, next_y]
                previous_tail = None
                spawn_apple()
            else:
                current_snake.append([next_x, next_y])
                head_pos = [next_x, next_y]
                tail_frozen = False
                previous_tail = current_snake.pop(0)

    progress_ratio = cell_progress / cell_start_progress

    screen.fill(background_color)
    
    if not game_over:
        pygame.draw.rect(screen, apple_color, (apple_pos[0] * cell_size, apple_pos[1] * cell_size, cell_size, cell_size))

        for i in range(cell_row_amount + 1):
            pygame.draw.line(screen, line_color, (i * cell_size, 0), (i * cell_size, WINDOW_HEIGHT - 30))
            pygame.draw.line(screen, line_color, (0, i * cell_size), (WINDOW_WIDTH, i * cell_size))

        for cell in current_snake[:-1]:
            fill_cell(cell[0], cell[1])

        head = current_snake[-1]
        hx, hy = head[0] * cell_size, head[1] * cell_size
        if direction == 0: hy += cell_size * progress_ratio
        elif direction == 1: hx -= cell_size * progress_ratio
        elif direction == 2: hy -= cell_size * progress_ratio
        elif direction == 3: hx += cell_size * progress_ratio
        pygame.draw.rect(screen, snake_color, (hx, hy, cell_size, cell_size))

        if not tail_frozen and previous_tail is not None:
            tx, ty = previous_tail[0] * cell_size, previous_tail[1] * cell_size
            next_cell = current_snake[0]
            tx += (next_cell[0] - previous_tail[0]) * cell_size * (1.0 - progress_ratio)
            ty += (next_cell[1] - previous_tail[1]) * cell_size * (1.0 - progress_ratio)
            pygame.draw.rect(screen, snake_color, (tx, ty, cell_size, cell_size))

        score_text = small_font.render(f"Score: {score:>3} | Highscore: {highscore:>3}", True, (0, 0, 0))
        screen.blit(score_text, (WINDOW_WIDTH / 2 - score_text.get_width() / 2, WINDOW_HEIGHT - 5 - score_text.get_height()))
    else:
        go_text = big_font.render("GAME OVER", True, (200, 0, 0))
        screen.blit(go_text, (WINDOW_WIDTH / 2 - go_text.get_width() / 2, 200))

        score_text = medium_font.render(f"Score: {score:>3} | Highscore: {highscore:>3}", True, (0, 0, 0))
        screen.blit(score_text, (WINDOW_WIDTH / 2 - score_text.get_width() / 2, 270))

        pygame.draw.rect(screen, (0, 0, 0), play_again_rect, border_radius=4)
        pa_text = medium_font.render("PLAY AGAIN", True, (255,255,255))
        screen.blit(pa_text, (play_again_rect.centerx - pa_text.get_width() / 2, play_again_rect.centery - pa_text.get_height() / 2))

    pygame.display.flip()

pygame.quit()
