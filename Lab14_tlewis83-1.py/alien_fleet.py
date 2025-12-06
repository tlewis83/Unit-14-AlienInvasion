"""
Alien Fleet Module
Handles creation, movement, and collision detection for the alien fleet.
"""

import pygame
from alien import Alien
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class AlienFleet:
    """
    Represents the fleet of alien invaders.

    Attributes:
        game (AlienInvasion): Reference to the main game instance.
        settings (Settings): Game settings for fleet behavior.
        fleet (pygame.sprite.Group): Group containing all alien sprites.
        fleet_direction (int): Horizontal direction of the fleet (1 = right, -1 = left).
        fleet_drop_speed (int): Speed at which the fleet drops vertically.
    """

    def __init__(self, game: 'AlienInvasion'):
        """
        Initialize the alien fleet.

        Args:
            game (AlienInvasion): The main game instance.
        """
        self.game = game
        self.settings = game.settings
        self.fleet = pygame.sprite.Group()
        self.fleet_direction = self.settings.fleet_direction
        self.fleet_drop_speed = self.settings.fleet_drop_speed

        self.create_fleet()

    def create_fleet(self):
        """
        Create a new fleet of aliens arranged in a rectangle formation.
        The fleet is offset to fit nicely on the screen.
        """
        alien_h = self.settings.alien_h
        alien_w = self.settings.alien_w
        screen_h = self.settings.screen_h
        screen_w = self.settings.screen_w

        fleet_h, fleet_w = self.calculate_fleet_size(alien_h, screen_h, alien_w, screen_w)
        y_offset, x_offset = self.calculate_offsets(alien_h, alien_w, screen_h, fleet_h, fleet_w)

        self._create_rectangle_fleet(alien_h, alien_w, fleet_h, fleet_w, y_offset, x_offset)

    def _create_rectangle_fleet(self, alien_h, alien_w, fleet_h, fleet_w, y_offset, x_offset):
        """
        Populate the fleet with Alien instances in a grid pattern.

        Args:
            alien_h (int): Height of a single alien.
            alien_w (int): Width of a single alien.
            fleet_h (int): Number of rows in the fleet.
            fleet_w (int): Number of columns in the fleet.
            y_offset (int): Vertical offset from top of the screen.
            x_offset (int): Horizontal offset from left of the screen.
        """
        for row in range(fleet_w):
            for col in range(fleet_h):
                current_y = alien_h * col + y_offset
                current_x = alien_w * row + x_offset
                if col % 2 == 0 or row % 2 == 0:
                    continue
                self._create_alien(current_x, current_y)

    def calculate_offsets(self, alien_h, alien_w, screen_h, fleet_h, fleet_w):
        """
        Calculate offsets to center the fleet on the screen.

        Args:
            alien_h (int): Height of a single alien.
            alien_w (int): Width of a single alien.
            screen_h (int): Height of the game screen.
            fleet_h (int): Number of rows in the fleet.
            fleet_w (int): Number of columns in the fleet.

        Returns:
            tuple[int, int]: (y_offset, x_offset)
        """
        half_screen = self.settings.screen_w * 1.5
        fleet_vertical_space = fleet_h * alien_h
        fleet_horizontal_space = fleet_w * alien_w
        y_offset = int((screen_h - fleet_vertical_space) // 2)
        x_offset = int((half_screen - fleet_horizontal_space) // 2)
        return y_offset, x_offset

    def calculate_fleet_size(self, alien_h, screen_h, alien_w, screen_w):
        """
        Determine the number of aliens that can fit in the vertical and horizontal directions.

        Args:
            alien_h (int): Height of a single alien.
            screen_h (int): Height of the game screen.
            alien_w (int): Width of a single alien.
            screen_w (int): Width of the game screen.

        Returns:
            tuple[int, int]: (fleet_h, fleet_w) number of rows and columns
        """
        fleet_h = (screen_h // alien_h)
        fleet_w = ((screen_w / 2) // alien_w)

        if fleet_h % 2 == 0:
            fleet_h -= 1
        else:
            fleet_h -= 2

        if fleet_w % 2 == 0:
            fleet_w -= 1
        else:
            fleet_w -= 2

        return int(fleet_h), int(fleet_w)

    def _create_alien(self, current_x: int, current_y: int):
        """
        Create a single alien and add it to the fleet.

        Args:
            current_x (int): X-coordinate for the alien.
            current_y (int): Y-coordinate for the alien.
        """
        new_alien = Alien(self, current_x, current_y)
        self.fleet.add(new_alien)

    def _check_fleet_edges(self):
        """
        Check if any aliens have reached the screen edges.
        If so, drop the fleet and reverse its direction.
        """
        for alien in self.fleet:
            if alien.check_edges():
                self._drop_alien_fleet()
                self.fleet_direction *= -1
                break

    def _drop_alien_fleet(self):
        """
        Move all aliens in the fleet downwards by fleet_drop_speed.
        """
        for alien in self.fleet:
            alien.x -= self.fleet_drop_speed

    def update_fleet(self):
        """
        Update the fleet position and check for edge collisions.
        Called every frame.
        """
        self._check_fleet_edges()
        self.fleet.update()

    def draw(self):
        """
        Draw all aliens in the fleet to the screen.
        """
        for alien in self.fleet:
            alien.draw_alien()

    def check_collisions(self, other_group):
        """
        Check for collisions between the fleet and another sprite group.

        Args:
            other_group (pygame.sprite.Group): The group to check collisions against.

        Returns:
            dict: Dictionary of collisions.
        """
        return pygame.sprite.groupcollide(self.fleet, other_group, True, True)

    def check_fleet_left(self):
        """
        Check if any alien has reached the left side of the screen.

        Returns:
            bool: True if any alien is at the left edge, else False.
        """
        for alien in self.fleet:
            if alien.rect.left <= 0:
                return True
        return False

    def check_destroyed_status(self):
        """
        Check if the fleet has been completely destroyed.

        Returns:
            bool: True if the fleet is empty, else False.
        """
        return not self.fleet
