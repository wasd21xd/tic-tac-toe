# Объявить класс.
class Board:
    """Класс который описывает игровое поле."""

    field_size = 3

    def __init__(self):
        self.board = [
            [' ' for _ in range(self.field_size)] for _ in range(self.field_size)
        ]

    def make_move(self, row, col, player):
        self.board[row][col] = player

    def display(self):
        for row in self.board:
            print('|'.join(row))
            print('-' * 5)

    def check_winner(self, player):
        """Проверяет, победил ли указанный игрок."""
        b = self.board
        size = self.field_size

        # Проверка строк и столбцов.
        for i in range(size):
            if all(b[i][j] == player for j in range(size)):
                return True
            if all(b[j][i] == player for j in range(size)):
                return True

        # Проверка главной диагонали (сверху-слева вниз-вправо).
        if all(b[i][i] == player for i in range(size)):
            return True

        # Проверка побочной диагонали (сверху-справа вниз-влево).
        if all(b[i][size - 1 - i] == player for i in range(size)):
            return True

        return False

    def check_draw(self):
        """Проверяет, заполнено ли всё поле (ничья)."""
        return all(
            self.board[row][col] != ' '
            for row in range(self.field_size)
            for col in range(self.field_size)
        )

    def __str__(self):
        return (
            "Объект игрового поля размером "
            f"{self.field_size}x{self.field_size}"
        )
