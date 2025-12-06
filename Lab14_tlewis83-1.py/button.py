"""
Button Module
Defines the Button class used for clickable buttons in the game(play button in this case)
"""

import pygame.font
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class Button:
    """
    Represents a clickable button on the screen.

    Attributes:
        game (AlienInvasion): Reference to the main game instance.
        screen (pygame.Surface): The game screen where the button is drawn.
        boundaries (pygame.Rect): Screen boundaries for positioning.
        settings (Settings): Game settings including button color, size, and font.
        font (pygame.font.Font): Font object for rendering button text.
        rect (pygame.Rect): Rectangular area of the button.
        msg_image (pygame.Surface): Rendered image of the button text.
        msg_image_rect (pygame.Rect): Rect for positioning the text image.
    """

    def __init__(self, game: 'AlienInvasion', msg: str):
        """
        Initialize a button with a text message.

        Args:
            game (AlienInvasion): The main game instance.
            msg (str): Text message to display on the button.
        """
        self.game = game
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.settings = game.settings
        self.font = pygame.font.Font(self.settings.font_file, self.settings.button_font_size)
        self.rect = pygame.Rect(0, 0, self.settings.button_w, self.settings.button_h)
        self.rect.center = self.boundaries.center
        self._prep_msg(msg)

    def _prep_msg(self, msg: str):
        """
        Render the text message and prepare it for drawing on the button.

        Args:
            msg (str): Text message to render.
        """
        self.msg_image = self.font.render(msg, True, self.settings.text_color, None)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw(self):
        """
        Draw the button and its text message on the screen.
        """
        self.screen.fill(self.settings.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)

    def check_clicked(self, mouse_pos):
        """
        Check if the button was clicked based on the mouse position.

        Args:
            mouse_pos (tuple[int, int]): The (x, y) position of the mouse click.

        Returns:
            bool: True if the button was clicked, False otherwise.
        """
        return self.rect.collidepoint(mouse_pos)
