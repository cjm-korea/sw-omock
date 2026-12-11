"""컨트롤러 계층: 오목 게임 유스케이스 및 도메인 규칙 조율."""

from dataclasses import dataclass

from omok.domain.model import OmokModel
from omok.domain.rules import (
    BLACK,
    EMPTY,
    can_place,
    is_double_three,
    is_forbidden,
    is_full,
    is_overline,
    is_win,
    next_turn,
)


@dataclass(frozen=True)
class CellViewState:
    """View가 개별 칸을 렌더링하는 데 필요한 읽기 전용 상태."""

    stone: str
    is_last: bool
    is_forbidden: bool


class OmokController:
    """사용자 입력을 받아 도메인 규칙을 검증하고 Model을 갱신하는 Controller."""

    def __init__(self, model: OmokModel):
        self.model = model

    def start_game(self, first: str):
        self.model.start_new_game(first)

    def new_game(self):
        self.model.go_to_start()

    def reset_home(self):
        self.model.reset_all()

    def undo_move(self) -> bool:
        """마지막 한 수를 되돌리고 그 돌을 둔 사람 차례로 복원한다."""
        if not self.model.can_undo:
            return False
        r, c = self.model.history.pop()
        self.model.stone = self.model.board[r][c]
        self.model.board[r][c] = EMPTY
        self.model.msg = ''
        return True

    def place_stone(self, r: int, c: int) -> bool:
        """(r, c)에 현재 차례의 돌을 놓고 승리·금지·무승부·차례 전환을 처리한다.

        Returns:
            bool: 상태가 변경되었으면 True, 무시되었으면 False.
        """
        if self.model.is_done or not can_place(self.model.board, r, c):
            return False

        stone = self.model.stone
        board = self.model.board
        board[r][c] = stone
        self.model.history.append((r, c))
        self.model.msg = ''

        if is_win(board, r, c):
            self.model.result = stone
            self.model.wins[stone] += 1
        elif stone == BLACK and is_overline(board, r, c):
            board[r][c] = EMPTY
            self.model.history.pop()
            self.model.msg = '흑은 장목(6목 이상)을 둘 수 없습니다.'
        elif stone == BLACK and is_double_three(board, r, c):
            board[r][c] = EMPTY
            self.model.history.pop()
            self.model.msg = '흑은 3-3 금지 자리입니다. 다른 곳에 두세요.'
        elif is_full(board):
            self.model.result = '무승부'
        else:
            self.model.stone = next_turn(stone)
        return True

    def get_cell_state(self, r: int, c: int) -> CellViewState:
        """View 렌더링을 위해 (r, c) 칸의 돌·마지막 수·금지 여부를 반환한다."""
        board = self.model.board
        forbidden = (not self.model.is_done) and is_forbidden(
            board, r, c, self.model.stone
        )
        return CellViewState(
            stone=board[r][c],
            is_last=(r, c) == self.model.last_move,
            is_forbidden=forbidden,
        )
