import csv
import io
import unittest
from export import export_people


class ExportTests(unittest.TestCase):
    def test_a_comma_in_a_name_keeps_the_team_in_the_second_column(self):
        rows = [["Ramos, Jo", "Docs"], ["Lin", "Mobile"]]
        result = list(csv.reader(io.StringIO(export_people(rows), newline=""), strict=True))
        self.assertEqual(result, [["name", "team"], *rows])

    def test_a_name_with_a_comma_and_quotes_round_trips(self):
        rows = [['Li, Ada "Ace"', "X"]]
        result = list(csv.reader(io.StringIO(export_people(rows), newline=""), strict=True))
        self.assertEqual(result, [["name", "team"], *rows])


if __name__ == "__main__":
    unittest.main()
