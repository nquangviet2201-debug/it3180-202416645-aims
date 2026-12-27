import unittest
from aims.dvd import DVD
from aims.search import search_by_title, search_by_category


class TestSearch(unittest.TestCase):

    def setUp(self):
        self.items = [
            DVD("DVD 1", 19.99, "Action"),
            DVD("DVD 2", 24.95, "Comedy"),
            DVD("DVD 3", 18.95, "Action"),
            DVD("The Avengers", 19.99, "Action")
        ]

    def test_search_by_category(self):
        results = search_by_category(self.items, "Action")
        self.assertEqual(len(results), 3)

    def test_search_by_title(self):
        results = search_by_title(self.items, "DVD 1")
        self.assertEqual(len(results), 1)

    def test_search_ignores_case(self):
        results = search_by_title(self.items, "avengers")
        self.assertEqual(len(results), 1)


if __name__ == "__main__":
    unittest.main()