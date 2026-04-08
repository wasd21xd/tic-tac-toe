import pygame

pygame.init()

# Константы
CELL_SIZE = 100
BOARD_SIZE = 3
WIDTH = HEIGHT = CELL_SIZE * BOARD_SIZE
LINE_WIDTH = 15

BG_COLOR = (28, 170, 156)
LINE_COLOR = (23, 145, 135)
X_COLOR = (84, 84, 84)
O_COLOR = (242, 235, 211)

X_WIDTH = 15
O_WIDTH = 15
SPACE = CELL_SIZE // 4

# Экран
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Крестики-нолики')


# Класс поля
class Board:
    def __init__(self):
        self.board = [[' ' for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]

    def make_move(self, row, col, player):
        self.board[row][col] = player

    def check_win(self, player):
        # строки
        for row in self.board:
            if all(cell == player for cell in row):
                return True

        # столбцы
        for col in range(BOARD_SIZE):
            if all(self.board[row][col] == player for row in range(BOARD_SIZE)):
                return True

        # диагонали
        if all(self.board[i][i] == player for i in range(BOARD_SIZE)):
            return True
        if all(self.board[i][BOARD_SIZE - i - 1] == player for i in range(BOARD_SIZE)):
            return True

        return False

    def is_draw(self):
        return all(cell != ' ' for row in self.board for cell in row)


# Рисуем сетку
def draw_lines():
    screen.fill(BG_COLOR)

    for i in range(1, BOARD_SIZE):
        pygame.draw.line(screen, LINE_COLOR, (0, i * CELL_SIZE), (WIDTH, i * CELL_SIZE), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (i * CELL_SIZE, 0), (i * CELL_SIZE, HEIGHT), LINE_WIDTH)


# Рисуем X и O
def draw_figures(board):
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            if board[row][col] == 'X':
                pygame.draw.line(
                    screen, X_COLOR,
                    (col * CELL_SIZE + SPACE, row * CELL_SIZE + SPACE),
                    (col * CELL_SIZE + CELL_SIZE - SPACE, row * CELL_SIZE + CELL_SIZE - SPACE),
                    X_WIDTH
                )
                pygame.draw.line(
                    screen, X_COLOR,
                    (col * CELL_SIZE + SPACE, row * CELL_SIZE + CELL_SIZE - SPACE),
                    (col * CELL_SIZE + CELL_SIZE - SPACE, row * CELL_SIZE + SPACE),
                    X_WIDTH
                )

            elif board[row][col] == 'O':
                pygame.draw.circle(
                    screen, O_COLOR,
                    (col * CELL_SIZE + CELL_SIZE // 2, row * CELL_SIZE + CELL_SIZE // 2),
                    CELL_SIZE // 2 - SPACE,
                    O_WIDTH
                )


# Сохранение результата
def save_result(result):
    with open('results.txt', 'a', encoding='utf-8') as f:
        f.write(result + '\n')


def main():
    game = Board()
    current_player = 'X'
    running = True

    draw_lines()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = event.pos

                row = mouse_y // CELL_SIZE
                col = mouse_x // CELL_SIZE

                if row < BOARD_SIZE and col < BOARD_SIZE:
                    if game.board[row][col] == ' ':
                        game.make_move(row, col, current_player)

                        if game.check_win(current_player):
                            print(f'Победил {current_player}')
                            save_result(f'Победил {current_player}')
                            running = False

                        elif game.is_draw():
                            print('Ничья')
                            save_result('Ничья')
                            running = False

                        else:
                            current_player = 'O' if current_player == 'X' else 'X'

        draw_lines()
        draw_figures(game.board)
        pygame.display.update()

    pygame.quit()


if __name__ == '__main__':
    main()