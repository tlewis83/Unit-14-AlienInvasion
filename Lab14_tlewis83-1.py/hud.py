"""
HUD Module
Handles the Heads-Up Display (HUD) for the game, including score, high score, 
maximum score, level, and remaining lives.
"""

import pygame.font
#from typing import TYPE_CHECKING

#if TYPE_CHECKING:
#    from alien_invasion import AlienInvasion


class HUD:
    """
    Manages the game's Heads-Up Display (HUD) showing scores, level, and lives.

    Attributes:
        game (AlienInvasion): Reference to the main game instance.
        settings (Settings): Game settings including fonts, colors, and sizes.
        screen (pygame.Surface): The game screen for drawing HUD elements.
        boundaries (pygame.Rect): Screen boundaries for positioning HUD elements.
        game_stats (GameStats): Reference to game statistics (score, level, lives).
        font (pygame.font.Font): Font used to render HUD text.
        padding (int): Spacing between HUD elements and screen edges.
        life_image (pygame.Surface): Image representing a life/ship.
        life_rect (pygame.Rect): Rect for positioning life image.
        score_image (pygame.Surface): Rendered image of the current score.
        score_rect (pygame.Rect): Rect for positioning score image.
        max_score_image (pygame.Surface): Rendered image of the max session score.
        max_score_rect (pygame.Rect): Rect for positioning max score image.
        hi_score_image (pygame.Surface): Rendered image of the high score.
        hi_score_rect (pygame.Rect): Rect for positioning high score image.
        level_image (pygame.Surface): Rendered image of the current level.
        level_rect (pygame.Rect): Rect for positioning level image.
    """

    def __init__(self, game: 'AlienInvasion'):
        """
        Initialize the HUD and prepare score, level, and lives display.

        Args:
            game (AlienInvasion): The main game instance.
        """
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.game_stats = game.game_stats
        self.font = pygame.font.Font(self.settings.font_file, self.settings.HUD_font_size)
        self.padding = 20

        self.update_scores()
        self._setup_life_image()
        self.update_level()

    def _setup_life_image(self):
        """
        Load and scale the ship image to represent lives on the HUD.
        """
        self.life_image = pygame.image.load(self.settings.ship_file)
        self.life_image = pygame.transform.scale(self.life_image, 
                                                 (self.settings.ship_w, self.settings.ship_h))
        self.life_rect = self.life_image.get_rect()

    def update_scores(self):
        """
        Update all score displays: current score, max score, and high score.
        """
        self._update_max_score()
        self._update_score()
        self._update_hi_score()

    def _update_score(self):
        """
        Update the current score display.
        """
        score_str = f'Score: {self.game_stats.score: ,.0f}'
        self.score_image = self.font.render(score_str, True, self.settings.text_color, None)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.boundaries.right - self.padding
        self.score_rect.top = self.max_score_rect.bottom + self.padding

    def _update_max_score(self):
        """
        Update the maximum score display for the current session.
        """
        max_score_str = f'Max-Score: {self.game_stats.max_score: ,.0f}'
        self.max_score_image = self.font.render(max_score_str, True, self.settings.text_color, None)
        self.max_score_rect = self.max_score_image.get_rect()
        self.max_score_rect.right = self.boundaries.right - self.padding
        self.max_score_rect.top = self.padding

    def _update_hi_score(self):
        """
        Update the all-time high score display.
        """
        hi_score_str = f'Hi-Score: {self.game_stats.hi_score: ,.0f}'
        self.hi_score_image = self.font.render(hi_score_str, True, self.settings.text_color, None)
        self.hi_score_rect = self.hi_score_image.get_rect()
        self.hi_score_rect.midtop = (self.boundaries.centerx, self.padding)

    def update_level(self):
        """
        Update the level display based on the current game level.
        """
        level_str = f'Level: {self.game_stats.level: ,.0f}'
        self.level_image = self.font.render(level_str, True, self.settings.text_color, None)
        self.level_rect = self.level_image.get_rect()
        self.level_rect.left = self.padding
        self.level_rect.top = self.life_rect.bottom + self.padding

    def _draw_lives(self):
        """
        Draw remaining player lives (ships) on the HUD.
        """
        current_x = self.padding
        current_y = self.padding
        for _ in range(self.game_stats.ships_left):
            self.screen.blit(self.life_image, (current_x, current_y))
            current_x += self.life_rect.width + self.padding

    def draw(self):
        """
        Draw the HUD elements (scores, level, and lives) on the screen.
        """
        self.screen.blit(self.hi_score_image, self.hi_score_rect)
        self.screen.blit(self.max_score_image, self.max_score_rect)
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self._draw_lives()
