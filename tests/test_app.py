import unittest
import sys
import os

# Add the root directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app

class TestApp(unittest.TestCase):

    def setUp(self):
        """Set up a test client for the app."""
        self.app = app.test_client()
        self.app.testing = True

    def test_index_page_loads(self):
        """Test that the index page loads correctly."""
        result = self.app.get('/')
        self.assertEqual(result.status_code, 200)
        self.assertIn(b'Business Name Generator', result.data)

    def test_generate_route(self):
        """Test the /generate route with a POST request."""
        result = self.app.post('/generate', data=dict(business_type='hair_salon'))
        self.assertEqual(result.status_code, 200)
        self.assertIn(b'Generated Names for Hair Salon', result.data)
        # Check if at least one list item is present
        self.assertIn(b'<li>', result.data)

    def test_generate_with_all_types(self):
        """Test the /generate route for all business types."""
        from name_generator.words import BUSINESS_TYPES
        for business_type in BUSINESS_TYPES.keys():
            with self.subTest(business_type=business_type):
                result = self.app.post('/generate', data=dict(business_type=business_type))
                self.assertEqual(result.status_code, 200)
                # Format the business type for the heading check
                expected_heading = f"Generated Names for {business_type.replace('_', ' ').title()}"
                self.assertIn(bytes(expected_heading, 'utf-8'), result.data)

if __name__ == '__main__':
    unittest.main()