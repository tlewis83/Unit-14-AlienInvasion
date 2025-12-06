"""
Settings Module
Defines all configurable settings for the Alien Invasion game, including 
screen properties, ship, bullet, alien, and UI settings.
Supports dynamic adjustments for increasing difficulty.
"""

from pathlib import Path


class Settings:
    """
    Stores all settings for Alien Invasion.

    Attributes:
        name (str): Name of the game.
        screen_w (int): Screen width in pixels.
        screen_h (int): Screen height in pixels.
        FPS (int): Frames per second for the game loop.
        bg_file (Path): Background image file path.
        difficulty_scale (float): Factor to increase game difficulty.
        scores_file (Path): File path to save/load high scores.
        
        ship_file (Path): File path for the ship image.
        ship_w (int): Ship width in pixels.
        ship_h (int): Ship height in pixels.
        
        bullet_file (Path): File path for bullet image.
        laser_sound (Path): Laser firing sound file.
        impact_sound (Path): Bullet-alien impact sound file.
        
        alien_file (Path): File path for alien image.
        alien_w (int): Alien width in pixels.
        alien_h (int): Alien height in pixels.
        fleet_direction (int): Horizontal movement direction of alien fleet (1=right, -1=left).
        
        button_w (int): Width of UI buttons.
        button_h (int): Height of UI buttons.
        button_color (tuple): RGB color for buttons.
        text_color (tuple): RGB color for text.
        button_font_size (int): Font size for buttons.
        HUD_font_size (int): Font size for HUD elements.
        font_file (Path): File path for game font.
        
        ship_speed (float): Current ship speed (dynamic setting).
        starting_ship_count (int): Number of ships at the start of the game.
        bullet_w (int): Bullet width in pixels.
        bullet_h (int): Bullet height in pixels.
        bullet_speed (float): Current bullet speed (dynamic setting).
        bullet_amount (int): Maximum bullets on screen at once.
        fleet_speed (float): Current alien fleet speed (dynamic setting).
        fleet_drop_speed (float): How far the fleet drops vertically when hitting an edge.
        alien_points (int): Points awarded for destroying an alien.
    """

    def __init__(self):
        """
        Initialize the static game settings.
        """
        self.name: str = 'Alien Invasion'
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60
        self.bg_file = Path.cwd() / 'Assets' / 'images' / 'Starbasesnow.png'
        self.difficulty_scale = 1.3
        self.scores_file = Path.cwd() / 'Assets' / 'file' / 'scores.json'

        self.ship_file = Path.cwd() / 'Assets' / 'images' / 'ship2(no bg).png'
        self.ship_w = 60
        self.ship_h = 40

        self.bullet_file = Path.cwd() / 'Assets' / 'images' / 'laserBlast.png'
        self.laser_sound = Path.cwd() / 'Assets' / 'sound' / 'laser.mp3'
        self.impact_sound = Path.cwd() / 'Assets' / 'Sound' / 'impactSound.mp3'

        self.alien_file = Path.cwd() / 'Assets' / 'images' / 'enemy_4.png'
        self.alien_w = 40
        self.alien_h = 40
        self.fleet_direction = 1

        self.button_w = 200
        self.button_h = 50
        self.button_color = (0, 135, 50)

        self.text_color = (255, 255, 255)
        self.button_font_size = 48
        self.HUD_font_size = 20
        self.font_file = Path.cwd() / 'Assets' / 'Fonts' / 'Silkscreen' / 'Silkscreen-bold.ttf'

    def initialize_dynamic_settings(self):
        """
        Initialize settings that change during gameplay, such as speeds and point values.
        Called at the start of a new game.
        """
        self.ship_speed = 5
        self.starting_ship_count = 3

        self.bullet_w = 80
        self.bullet_h = 25
        self.bullet_speed = 7
        self.bullet_amount = 5

        self.fleet_speed = 2
        self.fleet_drop_speed = 40
        self.alien_points = 50

    def increase_difficulty(self):
        """
        Increase dynamic game settings to make the game progressively harder.
        Scales ship speed, bullet speed, and fleet speed by the difficulty factor.
        """
        self.ship_speed *= self.difficulty_scale
        self.bullet_speed *= self.difficulty_scale
        self.fleet_speed *= self.difficulty_scale
