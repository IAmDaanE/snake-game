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
        if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    pass
                elif event.key == pygame.K_LEFT:
                    pass
                elif event.key == pygame.K_UP:
                    pass
                elif event.key == pygame.K_DOWN:
                    pass

    screen.fill(background_color)
    for i in range(int(WINDOW_WIDTH / cell_size)):
         pygame.draw.rect(screen, line_color, (i * cell_size, 0, 1, WINDOW_HEIGHT))
    pygame.draw.rect(screen, line_color, (WINDOW_WIDTH - 1, 0, 1, WINDOW_HEIGHT))
    for i in range(int(WINDOW_HEIGHT / cell_size)):
         pygame.draw.rect(screen, line_color, (0, i * cell_size, WINDOW_WIDTH, 1))
    pygame.draw.rect(screen, line_color, (0, WINDOW_HEIGHT - 1, WINDOW_WIDTH, 1))
    fill_cell(10, 10)
    pygame.display.update()
    clock.tick(60)