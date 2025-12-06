"""
Alien Module
Defines the Alien class used for creating and controlling individual alien invaders.
"""

import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_fleet import AlienFleet


class Alien(Sprite):
    """
    Represents a single alien in the alien fleet.

    Attributes:
        fleet (AlienFleet): Reference to the parent alien fleet.
        screen (pygame.Surface): The game screen for drawing.
        boundaries (pygame.Rect): Screen boundaries for edge detection.
        settings (Settings): Game settings (speed, size, image file, etc.).
        image (pygame.Surface): The visual representation of the alien.
        rect (pygame.Rect): Rectangular area of the alien for positioning.
        x (float): Horizontal position for precise movement.
        y (float): Vertical position for precise movement.
    """

    def __init__(self, fleet: 'AlienFleet', x: float, y: float):
        """
        Initialize an alien instance.

        Args:
            fleet (AlienFleet): The alien fleet this alien belongs to.
            x (float): Initial horizontal position of the alien.
            y (float): Initial vertical position of the alien.
        """
        super().__init__()
        self.fleet = fleet
        self.screen = fleet.game.screen
        self.boundaries = fleet.game.screen.get_rect()
        self.settings = fleet.game.settings

        # Load and transform alien image
        self.image = pygame.image.load(self.settings.alien_file)
        angle = 270.0  # Rotate to face left
        self.image = pygame.transform.rotate(self.image, angle)
        self.image = pygame.transform.scale(self.image, 
                                            (self.settings.alien_w, self.settings.alien_h))

        # Set the alien's rect
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        # Store exact float positions for smooth movement
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    def update(self):
        """
        Update the alien's position based on the fleet's direction and speed.
        Movement is vertical in this implementation.
        """
        temp_speed = self.settings.fleet_speed
        self.y += temp_speed * self.fleet.fleet_direction
        self.rect.y = self.y
        self.rect.x = self.x

    def check_edges(self):
        """
        Check if the alien has reached the top or bottom screen boundaries.

        Returns:
            bool: True if the alien is at the top or bottom edge, else False.
        """
        return self.rect.bottom >= self.boundaries.bottom or self.rect.top <= self.boundaries.top

    def draw_alien(self):
        """
        Draw the alien at its current position on the screen.
        """
        self.screen.blit(self.image, self.rect)
