"""콘솔 오목 진입점 (Composition Root)."""

from omok.controller.game_controller import OmokController
from omok.domain.model import OmokModel
from omok.view.console_view import ConsoleOmokView


def main():
    model = OmokModel()
    controller = OmokController(model)
    view = ConsoleOmokView(controller)
    view.run()


if __name__ == '__main__':
    main()
