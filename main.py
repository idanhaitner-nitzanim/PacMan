import arcade

from constants import WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE
from game import PacmanGame


def main():
    window = arcade.Window(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
    game_view = PacmanGame()
    game_view.setup()
    window.show_view(game_view)
    arcade.run()


if __name__ == "__main__":
    main()
