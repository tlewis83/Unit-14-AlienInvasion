"""
Arsenal Module
Handles the player's arsenal of bullets, including firing, updating, 
and removing offscreen bullets.
"""

import pygame
import settings
from bullet import Bullet
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class Arsenal:
    """
    Manages all bullets fired by the player's ship.

    Attributes:
        game (AlienInvasion): Reference to the main game instance.
        settings (Settings): Game settings including bullet speed and max bullets.
        arsenal (pygame.sprite.Group): Group containing all active bullets.
        screen (pygame.Surface): The game screen for drawing bullets.
    """

    def __init__(self, game: 'AlienInvasion'):
        """
        Initialize the arsenal for the player's ship.

        Args:
            game (AlienInvasion): The main game instance.
        """
        self.game = game
        self.settings = game.settings
        self.arsenal = pygame.sprite.Group()
        self.screen = game.screen

    def update_arsenal(self):
        """
        Update the position of all bullets and remove any that have gone offscreen.
        """
        self.arsenal.update()
        self._remove_bullets_offscreen()

    def _remove_bullets_offscreen(self):
        """
        Remove bullets that have moved beyond the right edge of the screen.
        """
        for bullet in self.arsenal.copy():
            if bullet.rect.left >= 1200:  # Hardcoded for screen width; could use self.settings.screen_w
                self.arsenal.remove(bullet)

    def draw(self):
        """
        Draw all active bullets on the screen.
        """
        for bullet in self.arsenal:
            bullet.draw_bullet()

    def fire_bullet(self):
        """
        Fire a new bullet if the maximum allowed bullets has not been reached.

        Returns:
            bool: True if a bullet was fired, False otherwise.
        """
        if len(self.arsenal) < self.settings.bullet_amount:
            new_bullet = Bullet(self.game)
            self.arsenal.add(new_bullet)
            return True
        return False
