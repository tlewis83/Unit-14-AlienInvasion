import pygame
from typing import TYPE_CHECKING
from time import time

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from arsenal import Arsenal

class Ship:

    def __init__(self, game: 'AlienInvasion', arsenal: 'Arsenal'):
        """Initialize the ship and its starting position."""
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = self.screen.get_rect()

        self.image = pygame.image.load(self.settings.ship_file)
        angle = float(270)
        self.image = pygame.transform.rotate(self.image, angle)
        self.image = pygame.transform.scale(self.image, (self.settings.ship_w, self.settings.ship_h))

        self.rect = self.image.get_rect()
        self._center_ship()
        self.moving_right = False
        self.moving_left = False
        self.arsenal = arsenal

        # --- Speed boost variables ---
        self.speed_boost = False
        self.boost_multiplier = 2.0  # Ship moves 2x faster when active
        self.boost_duration = 1.5    # Seconds
        self.boost_start_time = None

    def _center_ship(self):
        """Center the ship on the left side of the screen."""
        self.rect.midleft = self.boundaries.midleft
        self.y = float(self.rect.y)

    def update(self):
        """Update the ship's position and arsenal, and handle speed boost timer."""
        self._update_ship_movement()
        self.arsenal.update_arsenal()

        # Disable speed boost after duration
        if self.speed_boost and time() - self.boost_start_time >= self.boost_duration:
            self.speed_boost = False
            self.boost_start_time = None

    def _update_ship_movement(self):
        """Move the ship up or down within screen boundaries."""
        temp_speed = self.settings.ship_speed
        if self.speed_boost:
            temp_speed *= self.boost_multiplier

        if self.moving_right and self.rect.bottom < self.boundaries.bottom:
            self.y += temp_speed
        if self.moving_left and self.rect.top > self.boundaries.top:
            self.y -= temp_speed

        self.rect.y = self.y

    def draw(self):
        """Draw the ship and its arsenal on the screen."""
        self.arsenal.draw()
        self.screen.blit(self.image, self.rect)

    def fire(self):
        """Fire a bullet from the ship's arsenal."""
        return self.arsenal.fire_bullet()
    
    def check_collisions(self, other_group):
        """Check if the ship collides with aliens or other groups."""
        if pygame.sprite.spritecollideany(self, other_group):
            self._center_ship()
            return True
        return False
