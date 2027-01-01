import os
import unittest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame

from main import HaroldPlayer, Platform, generate_sound


class TestIcyTowerGame(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pygame.mixer.pre_init(44100, -16, 1, 512)
        pygame.init()
        pygame.mixer.init()

    @classmethod
    def tearDownClass(cls):
        pygame.quit()

    def test_player_initialization(self):
        player = HaroldPlayer()
        self.assertEqual(player.width, 32)
        self.assertEqual(player.height, 46)
        self.assertFalse(player.on_ground)
        self.assertTrue(player.facing_right)

    def test_player_movement_limits(self):
        player = HaroldPlayer()
        player.x = 5
        player.update(pygame.key.get_pressed())
        self.assertGreaterEqual(player.x, 15)

    def test_platform_generation(self):
        platform = Platform(200, 3)
        self.assertEqual(platform.level_num, 3)
        self.assertEqual(platform.height, 16)
        self.assertGreaterEqual(platform.width, 80)

    def test_sound_generator(self):
        sound = generate_sound(440, 0.1, "jump")
        self.assertIsInstance(sound, pygame.mixer.Sound)


if __name__ == "__main__":
    unittest.main()
