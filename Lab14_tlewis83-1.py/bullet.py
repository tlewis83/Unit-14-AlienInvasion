"""
Bullet Module
Defines the Bullet class used for projectiles fired by the player's ship.
"""

import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class Bullet(Sprite):
    """
    Represents a single bullet fired by the player's ship.

    Attributes:
        screen (pygame.Surface): The game screen for drawing the bullet.
        settings (Settings): Game settings including bullet speed and dimensions.
        image (pygame.Surface): The visual representation of the bullet.
        rect (pygame.Rect): Rectangular area of the bullet for positioning.
        x (float): Horizontal position for precise movement.
    """

    def __init__(self, game: 'AlienInvasion'):
        """
        Initialize a bullet instance at the ship's current position.

        Args:
            game (AlienInvasion): The main game instance.
        """
        super().__init__()

        self.screen = game.screen
        self.settings = game.settings

        # Load and transform bullet image
        self.image = pygame.image.load(self.settings.bullet_file)
        angle = 270.0  # Rotate to face left
        self.image = pygame.transform.rotate(self.image, angle)
        self.image = pygame.transform.scale(self.image, 
                                            (self.settings.bullet_w, self.settings.bullet_h))

        # Set the bullet's rect starting at the ship's position
        self.rect = self.image.get_rect()
        self.rect.midleft = game.ship.rect.midleft

        # Store exact float position for smooth movement
        self.x = float(self.rect.x)

    def update(self):
        """
        Move the bullet horizontally across the screen.
        """
        self.x += self.settings.bullet_speed
        self.rect.x = self.x

    def draw_bullet(self):
        """
        Draw the bullet at its current position on the screen.
        """
        self.screen.blit(self.image, self.rect)
