"""Unit tests for selected Python learning projects.

Run from the repository root:
    python -m unittest discover -s tests -v
"""

import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load_module(relative_path, module_name):
    """Load a project script by its repository-relative path."""
    file_path = ROOT / relative_path
    if not file_path.is_file():
        raise FileNotFoundError(
            f"Expected project script was not found: {file_path}"
        )
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load {file_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


number_pattern = load_module(
    "functions-and-logic/number-pattern-generator.py",
    "number_pattern_project",
)
rpg_calculator = load_module(
    "functions-and-logic/rpg-character-calculator.py",
    "rpg_calculator_project",
)
configuration = load_module(
    "functions-and-logic/user-configuration-manager.py",
    "user_configuration_project",
)


class TestNumberPattern(unittest.TestCase):
    def test_generates_sequence(self):
        self.assertEqual(number_pattern.number_pattern(5), "1 2 3 4 5")

    def test_rejects_zero(self):
        self.assertEqual(
            number_pattern.number_pattern(0),
            "Argument must be an integer greater than 0.",
        )

    def test_rejects_negative_number(self):
        self.assertEqual(
            number_pattern.number_pattern(-2),
            "Argument must be an integer greater than 0.",
        )

    def test_rejects_non_integer(self):
        self.assertEqual(
            number_pattern.number_pattern("5"),
            "Argument must be an integer value.",
        )

    def test_rejects_boolean(self):
        self.assertEqual(
            number_pattern.number_pattern(True),
            "Argument must be an integer value.",
        )


class TestRPGCharacterCalculator(unittest.TestCase):
    def test_creates_valid_character(self):
        result = rpg_calculator.create_character("Hero", 3, 2, 2)
        self.assertIn("Hero", result)
        self.assertIn("STR", result)
        self.assertIn("INT", result)
        self.assertIn("CHA", result)

    def test_rejects_empty_name(self):
        self.assertEqual(
            rpg_calculator.create_character("", 3, 2, 2),
            "The character should have a name.",
        )

    def test_rejects_name_with_spaces(self):
        self.assertEqual(
            rpg_calculator.create_character("Hero One", 3, 2, 2),
            "The character name should not contain spaces.",
        )

    def test_rejects_name_longer_than_ten_characters(self):
        self.assertEqual(
            rpg_calculator.create_character("SuperLongHero", 3, 2, 2),
            "The character name is too long.",
        )

    def test_rejects_boolean_as_stat(self):
        self.assertEqual(
            rpg_calculator.create_character("Hero", True, 3, 3),
            "All stats should be integers.",
        )

    def test_requires_seven_total_stat_points(self):
        self.assertEqual(
            rpg_calculator.create_character("Hero", 2, 2, 2),
            "The character should start with 7 points.",
        )


class TestUserConfigurationManager(unittest.TestCase):
    def setUp(self):
        self.settings = {"theme": "light", "notifications": "enabled"}

    def test_adds_setting_and_normalizes_case(self):
        result = configuration.add_setting(
            self.settings, ("LANGUAGE", "ENGLISH")
        )
        self.assertEqual(self.settings["language"], "english")
        self.assertIn("successfully", result)

    def test_does_not_add_duplicate_setting(self):
        result = configuration.add_setting(
            self.settings, ("THEME", "DARK")
        )
        self.assertEqual(self.settings["theme"], "light")
        self.assertIn("already exists", result)

    def test_updates_existing_setting(self):
        result = configuration.update_setting(
            self.settings, ("THEME", "DARK")
        )
        self.assertEqual(self.settings["theme"], "dark")
        self.assertIn("successfully", result)

    def test_does_not_update_missing_setting(self):
        result = configuration.update_setting(
            self.settings, ("language", "english")
        )
        self.assertNotIn("language", self.settings)
        self.assertIn("does not exist", result)

    def test_deletes_existing_setting(self):
        result = configuration.delete_setting(self.settings, "THEME")
        self.assertNotIn("theme", self.settings)
        self.assertIn("deleted successfully", result)

    def test_reports_missing_setting_on_delete(self):
        result = configuration.delete_setting(self.settings, "language")
        self.assertEqual(result, "Setting not found!")

    def test_views_current_settings(self):
        result = configuration.view_settings(self.settings)
        self.assertIn("Current User Settings:", result)
        self.assertIn("Theme: light", result)
        self.assertIn("Notifications: enabled", result)

    def test_reports_empty_settings(self):
        self.assertEqual(
            configuration.view_settings({}),
            "No settings available.",
        )


if __name__ == "__main__":
    unittest.main()
