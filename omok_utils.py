"""하위 호환 퍼사드: 기존 블록 1~12 인터페이스를 그대로 유지한다."""

from omok.domain.rules import (
    BLACK,
    DIRECTIONS,
    EMPTY,
    SIZE,
    WHITE,
    WIN,
    can_place,
    count_dir,
    in_board,
    is_double_three,
    is_forbidden,
    is_full,
    is_open_three,
    is_overline,
    is_win,
    make_board,
    next_turn,
)
from omok.view.console_view import format_board as board_text

__all__ = [
    'SIZE',
    'WIN',
    'EMPTY',
    'BLACK',
    'WHITE',
    'DIRECTIONS',
    'make_board',
    'in_board',
    'can_place',
    'count_dir',
    'is_win',
    'is_open_three',
    'is_double_three',
    'is_full',
    'next_turn',
    'board_text',
    'is_overline',
    'is_forbidden',
]
