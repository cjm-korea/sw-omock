"""Streamlit 웹 오목 진입점 (Composition Root)."""

import streamlit as st

from omok.controller.game_controller import OmokController
from omok.domain.model import OmokModel
from omok.view.streamlit_view import StreamlitOmokView


def main():
    StreamlitOmokView.configure_page()
    model = OmokModel(store=st.session_state)
    controller = OmokController(model)
    view = StreamlitOmokView(controller)
    view.render()


main()
