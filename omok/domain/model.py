"""모델 계층: UI 프레임워크에 독립적인 오목 게임 상태(Model)."""

from omok.domain.rules import BLACK, WHITE, make_board


class OmokModel:
    """오목 게임의 모든 상태를 보관하는 Model.

    dict 호환 저장소(store)를 주입받아 콘솔(dict)과 웹(st.session_state)에서
    동일한 모델을 그대로 재사용한다.
    """

    def __init__(self, store=None):
        self._store = store if store is not None else {}
        if 'page' not in self._store:
            self.reset_all()

    @property
    def page(self):
        return self._store['page']

    @page.setter
    def page(self, value):
        self._store['page'] = value

    @property
    def board(self):
        return self._store['board']

    @board.setter
    def board(self, value):
        self._store['board'] = value

    @property
    def stone(self):
        return self._store['stone']

    @stone.setter
    def stone(self, value):
        self._store['stone'] = value

    @property
    def result(self):
        return self._store['result']

    @result.setter
    def result(self, value):
        self._store['result'] = value

    @property
    def msg(self):
        return self._store['msg']

    @msg.setter
    def msg(self, value):
        self._store['msg'] = value

    @property
    def history(self):
        return self._store['history']

    @history.setter
    def history(self, value):
        self._store['history'] = value

    @property
    def wins(self):
        return self._store['wins']

    @wins.setter
    def wins(self, value):
        self._store['wins'] = value

    @property
    def is_done(self):
        return self.result != ''

    @property
    def last_move(self):
        return self.history[-1] if self.history else None

    @property
    def can_undo(self):
        return (not self.is_done) and bool(self.history)

    def start_new_game(self, first):
        """전적은 유지하고 새 판을 시작한다."""
        self.board = make_board()
        self.stone = first if first in (BLACK, WHITE) else BLACK
        self.result = ''
        self.msg = ''
        self.history = []
        self.page = 'play'

    def go_to_start(self):
        """전적을 유지한 채 시작 화면으로 돌아간다."""
        self.page = 'start'

    def reset_all(self):
        """전적까지 0승으로 초기화하고 시작 화면으로 돌아간다."""
        self.wins = {BLACK: 0, WHITE: 0}
        self.board = make_board()
        self.stone = BLACK
        self.result = ''
        self.msg = ''
        self.history = []
        self.page = 'start'
