import pygame

WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600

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
dir = 0
current_snake = [head_pos]
game_over = False
speed_ratio = cell_start_progress / cell_progress

empty_cells = []
for i in range(cell_row_amount):
    for q in range(cell_row_amount):
        empty_cells.append([i, q])
empty_cells = [x for x in empty_cells if x != head_pos]

background_color = (255,255,255)
line_color = (0,0,0)
snake_color = (150, 0, 0)

def fill_cell(x, y):
     pygame.draw.rect(screen, snake_color, (x * cell_size, y * cell_size, cell_size + 1, cell_size + 1))

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if not game_over:
            if event.type == pygame.KEYDOWN and len(input_buffer) < 2:
                if event.key == pygame.K_UP and dir != 2:
                    input_buffer.append(0)
                elif event.key == pygame.K_RIGHT and dir != 3:
                    input_buffer.append(1)
                elif event.key == pygame.K_DOWN and dir != 0:
                    input_buffer.append(2)
                elif event.key == pygame.K_LEFT and dir != 1:
                    input_buffer.append(3)

    if not game_over:
        if cell_progress != 2:
            cell_progress -= game_speed
        else:
            if len(input_buffer) > 0:
                dir = input_buffer[0]
                input_buffer.pop(0)
            cell_progress = cell_start_progress
            if dir == 0:
                if head_pos[1] == 0:
                    game_over = True
                elif [head_pos[0], head_pos[1] - 1] in current_snake:
                    game_over = True
                else:
                    current_snake.append([head_pos[0], head_pos[1] - 1])
                    head_pos = [head_pos[0], head_pos[1] - 1]
            if dir == 1:
                if head_pos[0] == cell_row_amount:
                    game_over = True
                elif [head_pos[0] + 1, head_pos[1]] in current_snake:
                    game_over = True
                else:
                    current_snake.append([head_pos[0] + 1, head_pos[1]])
                    head_pos = [head_pos[0] + 1, head_pos[1]]
            if dir == 2:
                if head_pos[1] == cell_row_amount:
                    game_over = True
                elif [head_pos[0], head_pos[1] + 1] in current_snake:
                    game_over = True
                else:
                    current_snake.append([head_pos[0], head_pos[1] + 1])
                    head_pos = [head_pos[0], head_pos[1] + 1]
            if dir == 3:
                if head_pos[0] == 0:
                    game_over = True
                elif [head_pos[0] - 1, head_pos[1]] in current_snake:
                    game_over = True
                else:
                    current_snake.append([head_pos[0] - 1, head_pos[1]])
                    head_pos = [head_pos[0] - 1, head_pos[1]]

    speed_ratio = cell_progress / cell_start_progress

    print(cell_progress, end="   ")
    print(speed_ratio)
    
    if True: # displaying

        screen.fill(background_color)
        for i in range(int(WINDOW_WIDTH / cell_size)):
            pygame.draw.rect(screen, line_color, (i * cell_size, 0, 1, WINDOW_HEIGHT))
        pygame.draw.rect(screen, line_color, (WINDOW_WIDTH - 1, 0, 1, WINDOW_HEIGHT))
        for i in range(int(WINDOW_HEIGHT / cell_size)):
            pygame.draw.rect(screen, line_color, (0, i * cell_size, WINDOW_WIDTH, 1))
        pygame.draw.rect(screen, line_color, (0, WINDOW_HEIGHT - 1, WINDOW_WIDTH, 1))

        for cell in current_snake:
            if cell == current_snake[-1]:
                if dir == 0:
                    pygame.draw.rect(screen, snake_color, (cell[0] * cell_size, cell[1] * cell_size + cell_size * speed_ratio, cell_size, cell_size))
                elif dir == 1:
                    pygame.draw.rect(screen, snake_color, (cell[0] * cell_size - cell_size * speed_ratio, cell[1] * cell_size, cell_size, cell_size))
                elif dir == 2:
                    pygame.draw.rect(screen, snake_color, (cell[0] * cell_size, cell[1] * cell_size - cell_size * speed_ratio, cell_size, cell_size))
                elif dir == 3:
                    pygame.draw.rect(screen, snake_color, (cell[0] * cell_size + cell_size * speed_ratio, cell[1] * cell_size, cell_size, cell_size))
            else:
                fill_cell(cell[0], cell[1])

        pygame.display.update()
    clock.tick(60)