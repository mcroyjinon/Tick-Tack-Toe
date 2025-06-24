from __future__ import annotations


class TickTackToe:
    games: list[TickTackToe] = []

    
    def __init__(self, game_name: str) -> None:
        self.games.append(self)
        self.game_name: str = game_name

        self.spots: list[list[str,str,str]] = [
            [' ', ' ', ' '],
            [' ', ' ', ' '],
            [' ', ' ', '  ']
        ]

        self.print_game_state()

    def place_move(self, placement: tuple[int,int], move: str) -> None:
        column, row = placement
        self.spots[column][row] = move

        self.print_game_state()
        print(self.check_game_state())

    def print_game_state(self) -> None:
        print()
        for column_num in range(len(self.spots)):
            print('|'.join(self.spots[column_num]))
            print('-+-+-' if column_num != 2 else '')
        print('\n-----------------')

    def check_game_state(self) -> str:
        status: str = ''
        blanks: int = 0
        #Check Horizontals and Verticles
        for column_num in range(3):
            if 'Won' in status: return
            if self.spots[column_num][0] == self.spots[column_num][1] == self.spots[column_num][2] and self.spots[column_num][2] != ' ':
                status = f'{self.spots[column_num][0]} Won'
            if self.spots[0][column_num] == self.spots[1][column_num] == self.spots[2][column_num] and self.spots[0][column_num] != ' ':
                status = f'{self.spots[1][column_num]} Won'

            for row_num in range(3):
                if self.spots[column_num][row_num] == ' ':
                    blanks+=1

        # Check Right Diagnal
        if self.spots[0][0] == self.spots[1][1] == self.spots[2][2] and self.spots[0][0] != ' ' and 'Won' not in status:
            status = f'{self.spots[0][0]} Won'
        
        # Check Left Diagnal
        if self.spots[0][2] == self.spots[1][1] == self.spots[2][0] and self.spots[0][0] != ' ' and 'Won' not in status:
            status = f'{self.spots[0][2]} Won'

        if 'Won' not in status:
            if blanks == 0:
                status = 'Tie'
            else:
                status = 'Game Still Going'
        return status


if __name__ == '__main__':
    pass