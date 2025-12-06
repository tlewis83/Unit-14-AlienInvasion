"""
GameStats Module
Tracks and manages game statistics such as score, high score, level, and remaining ships.
Handles saving and loading high scores to a file.
"""

import json
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class GameStats:
    """
    Stores statistics for the current game session.

    Attributes:
        game (AlienInvasion): Reference to the main game instance.
        settings (Settings): Game settings including starting ship count and points.
        ships_left (int): Number of ships remaining for the player.
        score (int): Current score in the game session.
        level (int): Current game level.
        hi_score (int): Highest score ever achieved (loaded from file).
        max_score (int): Maximum score achieved in the current session.
        path (Path or str): File path used to save/load high scores.
    """

    def __init__(self, game: 'AlienInvasion'):
        """
        Initialize game statistics and load any saved high scores.

        Args:
            game (AlienInvasion): The main game instance.
        """
        self.game = game
        self.settings = game.settings
        self.max_score = 0
        self.init_saved_scores()
        self.reset_stats()

    def init_saved_scores(self):
        """
        Initialize high score from the saved file if it exists.
        If the file does not exist or is empty, create it with a default score of 0.
        """
        self.path = self.settings.scores_file
        if self.path.exists() and self.path.stat().__sizeof__() > 20:
            contents = self.path.read_text()
            scores = json.loads(contents)
            self.hi_score = scores.get('hi_score', 0)
        else:
            self.hi_score = 0
            self.save_scores()

    def save_scores(self):
        """
        Save the current high score to the specified file in JSON format.
        """
        scores = {'hi_score': self.hi_score}
        contents = json.dumps(scores, indent=4)
        try:
            self.path.write_text(contents)
        except FileNotFoundError as e:
            print(f'File Not Found: {e}')

    def reset_stats(self):
        """
        Reset statistics for a new game session.
        Sets ships left, score, and level to initial values.
        """
        self.ships_left = self.settings.starting_ship_count
        self.score = 0
        self.level = 1

    def update(self, collisions):
        """
        Update statistics after collisions occur.

        Args:
            collisions (dict): Dictionary of aliens hit by bullets.
        """
        self._update_score(collisions)
        self._update_max_score()
        self._update_hi_score()

    def _update_max_score(self):
        """
        Update the maximum score achieved in the current session.
        """
        if self.score > self.max_score:
            self.max_score = self.score

    def _update_hi_score(self):
        """
        Update the highest score ever achieved if current score exceeds it.
        """
        if self.score > self.hi_score:
            self.hi_score = self.score

    def _update_score(self, collisions):
        """
        Update the current score based on the number of collisions.

        Args:
            collisions (dict): Dictionary of aliens hit by bullets.
        """
        for alien in collisions.values():
            self.score += self.settings.alien_points

    def update_level(self):
        """
        Increase the game level by 1.
        """
        self.level += 1
