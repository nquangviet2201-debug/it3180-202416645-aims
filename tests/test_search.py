import unittest
from aims.dvd import DVD
from aims.search import search_by_title


class TestSearchCaseInsensitive(unittest.TestCase):

    def test_search_ignores_case(self):
        items = [
            DVD("The Avengers", 19.99)
        ]

        results = search_by_title(items, "avengers")

        self.assertEqual(len(results), 1)


if __name__ == "__main__":
    unittest.main()