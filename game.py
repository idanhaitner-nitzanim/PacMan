

import arcade

from constants import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    TILE_SIZE,
    LEVEL_MAP,
)
from characters import Pacman, Ghost, Coin, Wall


class PacmanGame(arcade.View):
    """
    מחלקת המשחק הראשית (תצוגה/מסך המשחק).
    """

    def __init__(self):
        super().__init__()

        self.background_color = arcade.color.BLACK

        self.player_list: arcade.SpriteList | None = None
        self.wall_list: arcade.SpriteList | None = None
        self.coin_list: arcade.SpriteList | None = None
        self.ghost_list: arcade.SpriteList | None = None

        self.player: Pacman | None = None

        self.start_x = 0
        self.start_y = 0

        self.game_over = False

    def setup(self):
        """אתחול המשחק (או אתחול מחדש)."""
        self.player_list = arcade.SpriteList()
        self.wall_list = arcade.SpriteList()
        self.coin_list = arcade.SpriteList()
        self.ghost_list = arcade.SpriteList()

        self.player = None
        self.game_over = False

        rows = len(LEVEL_MAP)

        for row_index, row in enumerate(LEVEL_MAP):
            for col_index, cell in enumerate(row):
                x = col_index * TILE_SIZE + TILE_SIZE / 2
                y = (rows - row_index - 1) * TILE_SIZE + TILE_SIZE / 2

                if cell == "#":
                    self.wall_list.append(Wall(x, y))
                elif cell == ".":
                    self.coin_list.append(Coin(x, y))
                elif cell == "P":
                    self.player = Pacman(x, y)
                    self.start_x = x
                    self.start_y = y
                    self.player_list.append(self.player)
                elif cell == "G":
                    ghost = Ghost(x, y)
                    self.ghost_list.append(ghost)

        if self.player is None:
            self.start_x = WINDOW_WIDTH / 2
            self.start_y = WINDOW_HEIGHT / 2
            self.player = Pacman(self.start_x, self.start_y)
            self.player_list.append(self.player)

    def on_draw(self):
        self.clear()

        self.wall_list.draw()
        self.coin_list.draw()
        self.ghost_list.draw()
        self.player_list.draw()

        arcade.draw_text(
            f"Score: {self.player.score}",
            10,
            WINDOW_HEIGHT - 20,
            arcade.color.WHITE,
            14,
        )
        arcade.draw_text(
            f"Lives: {self.player.lives}",
            10,
            WINDOW_HEIGHT - 40,
            arcade.color.WHITE,
            14,
        )

        if self.game_over:
            arcade.draw_text(
                "GAME OVER - press SPACE to restart",
                WINDOW_WIDTH / 2,
                WINDOW_HEIGHT / 2,
                arcade.color.RED,
                24,
                anchor_x="center",
            )

    def on_update(self, delta_time: float):
        # Update game state: move player, move ghosts, check collisions, update score/lives, handle game over
        if self.game_over:
            return

        old_x = self.player.center_x
        old_y = self.player.center_y
        self.player.move()

        if arcade.check_for_collision_with_list(self.player, self.wall_list):
            self.player.center_x = old_x
            self.player.center_y = old_y

        # תזוזת רוחות
        for ghost in self.ghost_list:
            old_x = ghost.center_x
            old_y = ghost.center_y

            ghost.update_state(delta_time)

            if arcade.check_for_collision_with_list(ghost, self.wall_list):
                ghost.center_x = old_x
                ghost.center_y = old_y
                ghost.pick_new_direction()

        # איסוף מטבעות
        coins_hit = arcade.check_for_collision_with_list(self.player, self.coin_list)
        for coin in coins_hit:
            self.player.score += coin.value
            coin.remove_from_sprite_lists()

        # פגיעה מרוחות
        ghosts_hit = arcade.check_for_collision_with_list(self.player, self.ghost_list)
        if ghosts_hit:
            self.player.lives -= 1

            self.player.center_x = self.start_x
            self.player.center_y = self.start_y
            self.player.change_x = 0
            self.player.change_y = 0

            if self.player.lives <= 0:
                self.game_over = True

    def on_key_press(self, key, modifiers):
        # handle key press to change player direction or restart game if it's over
        if self.game_over:
            if key == arcade.key.SPACE:
                self.setup()
            return

        if key == arcade.key.UP:
            self.player.change_y = 1
            self.player.change_x = 0
        elif key == arcade.key.DOWN:
            self.player.change_y = -1
            self.player.change_x = 0
        elif key == arcade.key.LEFT:
            self.player.change_x = -1
            self.player.change_y = 0
        elif key == arcade.key.RIGHT:
            self.player.change_x = 1
            self.player.change_y = 0

    def on_key_release(self, key, modifiers):
        # handle key release to stop movement when arrow keys are released
        if key in (arcade.key.UP, arcade.key.DOWN):
            self.player.change_y = 0
        elif key in (arcade.key.LEFT, arcade.key.RIGHT):
            self.player.change_x = 0

    def vblablj m dkljkn dlkj dlkjkljhkld:
