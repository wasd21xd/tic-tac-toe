import pygame
import sys
from gameparts import Board
from gameparts.exceptions import FieldIndexError, CellOccupiedError

pygame.init()

WIDTH, HEIGHT = 300, 350
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Крестики-Нолики")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED   = (220, 50, 50)
BLUE  = (50, 50, 220)
GRAY  = (200, 200, 200)

font = pygame.font.SysFont(None, 40)
small_font = pygame.font.SysFont(None, 28)

def draw_board(game, current_player, message):
    screen.fill(WHITE)

    # Сетка
    for i in range(1, 3):
        pygame.draw.line(screen, BLACK, (i * 100, 0), (i * 100, 300), 2)
        pygame.draw.line(screen, BLACK, (0, i * 100), (300, i * 100), 2)

    # Фигуры
    for row in range(3):
        for col in range(3):
            cell = game.board[row][col]
            cx = col * 100 + 50
            cy = row * 100 + 50
            if cell == 'X':
                pygame.draw.line(screen, RED, (cx-30, cy-30), (cx+30, cy+30), 4)
                pygame.draw.line(screen, RED, (cx+30, cy-30), (cx-30, cy+30), 4)
            elif cell == 'O':
                pygame.draw.circle(screen, BLUE, (cx, cy), 35, 4)

    # Статус внизу
    pygame.draw.rect(screen, GRAY, (0, 300, 300, 50))
    if message:
        text = small_font.render(message, True, BLACK)
    else:
        text = small_font.render(f"Ход: {current_player}", True, BLACK)
    screen.blit(text, (10, 315))

    pygame.display.flip()

def main():
    game = Board()
    current_player = 'X'
    message = ""
    game_over = False

    draw_board(game, current_player, message)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                x, y = event.pos
                if y < 300:  # клик по полю, не по статусу
                    col = x // 100
                    row = y // 100
                    try:
                        if game.board[row][col] != ' ':
                            raise CellOccupiedError
                        game.make_move(row, col, current_player)

                        if game.check_winner(current_player):
                            message = f"Игрок {current_player} победил! 🎉"
                            game_over = True
                        elif game.check_draw():
                            message = "Ничья!"
                            game_over = True
                        else:
                            current_player = 'O' if current_player == 'X' else 'X'
                            message = ""
                    except CellOccupiedError:
                        message = "Клетка занята!"

            draw_board(game, current_player, message)

if __name__ == '__main__':
    main()