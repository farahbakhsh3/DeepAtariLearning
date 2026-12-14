import unittest

from action_keys import (
    Action_Keys,
    action_keys_Convert_Enduro,
    action_keys_Convert_SpaceInvaders,
    action_keys_text,
)


class ActionKeyMappingTests(unittest.TestCase):
    def test_enduro_maps_action_15_to_left_fire(self):
        self.assertEqual(action_keys_Convert_Enduro("15"), "8")
        self.assertEqual(action_keys_Convert_Enduro("14"), "7")

    def test_space_invaders_explicitly_handles_action_15(self):
        self.assertEqual(action_keys_Convert_SpaceInvaders("15"), "0")
        self.assertEqual(action_keys_Convert_SpaceInvaders("14"), "0")

    def test_general_action_text_names_action_15(self):
        self.assertIn("Up-Left-Fire", action_keys_text("15"))
        self.assertIn("Up-Right-Fire", action_keys_text("14"))

    def test_action_keys_facade_uses_enduro_mapping(self):
        self.assertEqual(Action_Keys("Enduro").action_keys_Convert("15"), "8")


if __name__ == "__main__":
    unittest.main()
