import unittest
import sys
import os

# Add the root directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from name_generator.generator import generate_names
from name_generator.words import BUSINESS_TYPES

class TestNameGenerator(unittest.TestCase):

    def test_generate_names_returns_list(self):
        """Test that generate_names returns a list of strings."""
        names = generate_names('hair_salon')
        self.assertIsInstance(names, list)
        if names:
            self.assertIsInstance(names[0], str)

    def test_generate_names_correct_count(self):
        """Test that generate_names returns the correct number of names."""
        names = generate_names('spa', count=5)
        self.assertEqual(len(names), 5)

    def test_generate_names_invalid_type(self):
        """Test that generate_names returns an empty list for an invalid type."""
        names = generate_names('non_existent_type')
        self.assertEqual(len(names), 0)

    def test_all_business_types(self):
        """Test name generation for all defined business types."""
        for business_type in BUSINESS_TYPES:
            with self.subTest(business_type=business_type):
                names = generate_names(business_type)
                self.assertEqual(len(names), 10)
                self.assertTrue(all(isinstance(name, str) for name in names))

if __name__ == '__main__':
    unittest.main()