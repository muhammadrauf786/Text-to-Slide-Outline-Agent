import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestSlideGenerator(unittest.TestCase):
    def test_imports(self):
        import slide_generator
        self.assertTrue(hasattr(slide_generator, 'generate_slides'))

if __name__ == '__main__':
    unittest.main()
