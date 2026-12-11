"""Streamlit 웹 뷰 계층: 오목 UI 렌더링 전용 모듈."""

import streamlit as st

from omok.controller.game_controller import OmokController
from omok.domain.rules import BLACK, EMPTY, SIZE, WHITE

MARK = {BLACK: '⚫', WHITE: '⚪', EMPTY: '\u3000'}

MOBILE_CSS = '''
<style>
@media (max-width: 640px) {
    div[data-testid="stHorizontalBlock"] { flex-wrap: nowrap !important; gap: 2px !important; }
    div[data-testid="stHorizontalBlock"] > div { min-width: 0 !important; flex: 1 1 0 !important; width: auto !important; }
    div[data-testid="stHorizontalBlock"] button { padding: 0 !important; min-height: 1.6rem !important; }
    div[data-testid="stVerticalBlock"] { gap: 3px !important; }
}
</style>
'''

RULES_MARKDOWN = '''
**게임 규칙**
- 15×15 판에 흑과 백이 번갈아 한 개씩 돌을 놓는다.
- **흑 승리**: 가로 · 세로 · 대각선으로 **정확히 5개**를 이으면 승리한다. (**3-3 · 장목(6목 이상) 금지** — 흑 차례에 금지 자리는 ❌로 표시되며 둘 수 없다.)
- **백 승리**: 가로 · 세로 · 대각선으로 **5개 이상**을 이으면 승리한다. (**3-3 허용 · 6목 이상도 승리**)
- 마지막에 둔 돌은 빨간 버튼으로 표시된다.
- [무르기] : 마지막 한 수를 되돌리고 그 돌을 둔 사람이 다시 둔다.
- [새 게임] : 전적은 그대로, 먼저 둘 돌을 다시 고른다.
- [처음으로 돌아가기] : 전적을 0승부터 다시 시작한다.
'''


class StreamlitOmokView:
    """OmokController의 상태를 Streamlit 위젯으로 렌더링하는 View."""

    def __init__(self, controller: OmokController):
        self.controller = controller

    @staticmethod
    def configure_page():
        st.set_page_config(page_title='오목', layout='wide')
        st.markdown(MOBILE_CSS, unsafe_allow_html=True)

    def render(self):
        st.title('⚫ 오목 ⚪')
        if self.controller.model.page == 'start':
            self._render_start_screen()
        else:
            self._render_play_screen()
        self._render_footer()

    def _render_start_screen(self):
        first = st.radio('먼저 둘 돌을 고르세요', [BLACK, WHITE], horizontal=True)
        if st.button('게임 시작', type='primary'):
            self.controller.start_game(first)
            st.rerun()

    def _render_play_screen(self):
        model = self.controller.model
        done = model.is_done
        last = model.last_move

        if not done:
            st.write(f'**{MARK[model.stone]} {model.stone} 차례**입니다.')
        if last is not None:
            last_stone = model.board[last[0]][last[1]]
            st.caption(f'마지막 수 : {last_stone} ({last[0]}, {last[1]}) · 총 {len(model.history)}수')
        if model.msg:
            st.warning(model.msg)

        for r in range(SIZE):
            cols = st.columns(SIZE, gap='small')
            for c in range(SIZE):
                cell = self.controller.get_cell_state(r, c)
                label = '❌' if cell.is_forbidden else MARK[cell.stone]
                btn_type = 'primary' if cell.is_last else 'secondary'
                clicked = cols[c].button(
                    label,
                    key=f'{r}-{c}',
                    type=btn_type,
                    disabled=cell.is_forbidden,
                    use_container_width=True,
                )
                if clicked and self.controller.place_stone(r, c):
                    st.rerun()

        if model.result == '무승부':
            st.info('무승부입니다.')
        elif done:
            st.success(f'{model.result}이 이겼습니다!')

        c1, c2, c3 = st.columns(3)
        c1.button(
            '무르기',
            on_click=self.controller.undo_move,
            disabled=not model.can_undo,
            use_container_width=True,
        )
        c2.button('새 게임', on_click=self.controller.new_game, use_container_width=True)
        c3.button('처음으로 돌아가기', on_click=self.controller.reset_home, use_container_width=True)

    def _render_footer(self):
        wins = self.controller.model.wins
        st.subheader(f'전적 : 흑 {wins[BLACK]}승, 백 {wins[WHITE]}승')
        st.markdown(RULES_MARKDOWN)
