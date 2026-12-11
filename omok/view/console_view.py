"""콘솔 뷰 계층: 터미널 입출력 및 문자열 보드 포맷팅."""

from omok.controller.game_controller import OmokController
from omok.domain.rules import BLACK, EMPTY, SIZE, WHITE

CONSOLE_SHAPE = {BLACK: '●', WHITE: '○', EMPTY: '·'}


# [블록 10] 판을 화면용 글자로 (콘솔용)
def format_board(board):
    head = '   ' + ''.join(f'{c % 10} ' for c in range(SIZE))
    lines = [head]
    for r in range(SIZE):
        row_str = ' '.join(CONSOLE_SHAPE[board[r][c]] for c in range(SIZE))
        lines.append(f'{r:2} {row_str}')
    return '\n'.join(lines)


class ConsoleOmokView:
    """콘솔 환경에서 OmokController와 상호작용하는 View."""

    def __init__(self, controller: OmokController):
        self.controller = controller

    def run(self):
        first = input('먼저 둘 돌 (흑/백) : ').strip()
        self.controller.start_game(WHITE if first == WHITE else BLACK)

        while not self.controller.model.is_done:
            model = self.controller.model
            print(format_board(model.board))
            try:
                tokens = input(f'{model.stone} 차례 (행 열) : ').split()
                r = int(tokens[0])
                c = int(tokens[1])
            except (ValueError, IndexError):
                print('숫자 두 개를 띄어 입력하세요. 예) 7 7')
                continue

            if not self.controller.place_stone(r, c):
                print('둘 수 없는 칸입니다.')
                continue

            if model.msg:
                print(model.msg)

        model = self.controller.model
        print(format_board(model.board))
        if model.result == '무승부':
            print('무승부입니다.')
        else:
            print(f'{model.result}이 이겼습니다!')
