import unittest
import sys
import os

# Add project root directory to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.library import Library, LibraryError
class TestLibrarySprint2(unittest.TestCase):

    def setUp(self):
        self.library = Library()
        self.library.add_book("B1", "Python", "Guido")

    def test_borrow_available_book(self):
        self.library.borrow_book("B1")
        self.assertTrue(self.library.books["B1"]["borrowed"])

    def test_borrow_unavailable_book_raises_error(self):
        self.library.borrow_book("B1")
        with self.assertRaises(LibraryError):
            self.library.borrow_book("B1")

    def test_return_book_updates_status(self):
        self.library.borrow_book("B1")
        self.library.return_book("B1")
        self.assertFalse(self.library.books["B1"]["borrowed"])

class TestLibrarySprint3(unittest.TestCase):

    def setUp(self):
        self.library = Library()
        self.library.add_book("B1", "Python", "Guido")

    def test_report_contains_header(self):
        report = self.library.generate_report()
        self.assertIn("Book ID | Title | Author | Status", report)

    def test_report_contains_book_entry(self):
        report = self.library.generate_report()
        self.assertIn("B1 | Python | Guido | Available", report)
