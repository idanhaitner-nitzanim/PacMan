import random
import arcade

from constants import TILE_SIZE


class Character(arcade.Sprite):
    """Generic character class for Pacman and Ghosts."""
    def __init__(self, speed: float):
        """
        Constructor for Character.
        :param speed: Base movement speed in pixels per update.
        """
        super().__init__()
        self.speed = speed


class Pacman(Character):
    """
    Pacman – the main player character.
    Attributes:
    - lives (int): Number of lives the player has.
    - score (int): Current score.
    - change_x (int): Horizontal movement direction (-1, 0, 1).
    - change_y (int): Vertical movement direction (-1, 0, 1).
    """

    def __init__(self, x: float, y: float):
        """
        Constructor for Pacman.
        :param x: Initial X coordinate (in pixels).
        :param y: Initial Y coordinate (in pixels).
        """
        super().__init__(speed=2.5)

        radius = TILE_SIZE // 2 - 4
        texture = arcade.make_circle_texture(radius * 2, arcade.color.YELLOW)
        self.texture = texture
        self.width = texture.width
        self.height = texture.height

        self.center_x = x
        self.center_y = y

        self.change_x = 0
        self.change_y = 0

        self.lives = 3
        self.score = 0

    def move(self):
        """
        Updates the player's position based on the current movement direction and speed.
        """
        # כיוון (change_x / change_y) מוכפל במהירות (speed)
        self.center_x += self.change_x * self.speed
        self.center_y += self.change_y * self.speed


class Ghost(Character):
    """
    רוח שנעה בצורה רנדומלית במפה.

    מאפיינים:
        change_x (int): כיוון תנועה אופקי.
        change_y (int): כיוון תנועה אנכי.
        time_to_change_direction (float): שניות עד החלפת כיוון הבאה.
    """

    def __init__(self, x: float, y: float, color=arcade.color.RED):
        """
        Ghost constructor.
        :param x: X coordinate of the ghost center.
        :param y: Y coordinate of the ghost center.
        :param color: Color of the ghost (default: red).
        """

        # Ghost speed is slightly slower than Pacman to make the game more balanced
        super().__init__(speed=4.0)

        # יצירת טקסטורה עגולה בצבע הרוח
        radius = TILE_SIZE // 2 - 2
        texture = arcade.make_circle_texture(radius * 2, color)
        self.texture = texture
        self.width = texture.width
        self.height = texture.height

        self.center_x = x
        self.center_y = y

        # מהירות בכיווני X/Y (יחידות כיוון, לא פיקסלים)
        self.change_x = 0
        self.change_y = 0

        # טיימר להחלפת כיוון
        self.time_to_change_direction = 0.0

    def pick_new_direction(self):
        """
        בוחרת כיוון תנועה חדש בצורה רנדומלית.

        הכיוון יכול להיות:
        - ימין, שמאל, למעלה, למטה
        - או לעמוד במקום לפעמים (0, 0)
        """
        directions = [
            (1, 0),   # ימין
            (-1, 0),  # שמאל
            (0, 1),   # למעלה
            (0, -1),  # למטה
            (0, 0),   # לעמוד במקום לפעמים
        ]
        self.change_x, self.change_y = random.choice(directions)

        # הפעם הבאה שנחליף כיוון – בעוד 0.3 עד 1 שניות
        self.time_to_change_direction = random.uniform(0.3, 1.0)

    def update_state(self, delta_time: float = 1 / 60):
        """
        עדכון מצב הרוח בכל פריים.

        Args:
            delta_time: זמן שחלף מאז הפריים הקודם (בשניות).

        הפעולות:
        - מקטינה את הטיימר להחלפת כיוון.
        - אם הטיימר נגמר – בוחרת כיוון חדש.
        - מזיזה את הרוח לפי כיוון ומהירות.
        """
        # להקטין את הטיימר
        self.time_to_change_direction -= delta_time

        # אם הגיע הזמן – לבחור כיוון חדש
        if self.time_to_change_direction <= 0:
            self.pick_new_direction()

        # לזוז לפי הכיוון והמהירות
        self.center_x += self.change_x * self.speed
        self.center_y += self.change_y * self.speed


class Coin(arcade.Sprite):
    def __init__(self, x: float, y: float, value: int = 10):
        """
        Coin constructor.
        :param x: X coordinate of the coin center.
        :param y: Y coordinate of the coin center.
        :param value: Point value of the coin (default: 10).
        """
        super().__init__()
        radius = TILE_SIZE // 6
        texture = arcade.make_circle_texture(radius * 2, arcade.color.GOLD)
        self.texture = texture
        self.width = texture.width
        self.height = texture.height

        self.center_x = x
        self.center_y = y
        self.value = value


class Wall(arcade.Sprite):

    def __init__(self, x: float, y: float):
        """
        Wall constructor.
        :param x: X coordinate of the wall center.
        :param y: Y coordinate of the wall center.
        """
        super().__init__()
        texture = arcade.make_soft_square_texture(
            TILE_SIZE,
            arcade.color.LIGHT_CYAN,
        )
        self.texture = texture
        self.width = texture.width
        self.height = texture.height

        self.center_x = x
        self.center_y = y
