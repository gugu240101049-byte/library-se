import unittest
import sys
import os

# Add project root directory to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.library import Library, LibraryError


class TestLibrarySprint1(unittest.TestCase):

    def setUp(self):
        self.library = Library()

    def test_add_book_success(self):
        self.library.add_book("B1", "Python", "Guido")
        self.assertIn("B1", self.library.books)

    def test_add_duplicate_book_raises_error(self):
        self.library.add_book("B1", "Python", "Guido")
        with self.assertRaises(LibraryError):
            self.library.add_book("B1", "Java", "James")


if __name__ == "__main__":
    unittest.main()
