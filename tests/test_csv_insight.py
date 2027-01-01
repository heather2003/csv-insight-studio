import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from csv_insight import profile_csv

SAMPLE = """city,population,region
Taipei,2600000,North
Taichung,2800000,Central
Taipei,2600000,North
Kaohsiung,,South
"""


class TestProfileCsv(unittest.TestCase):
    def test_counts_and_duplicates(self):
        result = profile_csv(SAMPLE)
        self.assertEqual(result["rows"], 4)
        self.assertEqual(result["columns"], 3)
        self.assertEqual(result["duplicate_rows"], 1)

    def test_numeric_column_stats(self):
        pop = profile_csv(SAMPLE)["column_profiles"][1]
        self.assertEqual(pop["type"], "number")
        self.assertEqual(pop["missing"], 1)
        self.assertEqual(pop["min"], 2600000.0)
        self.assertEqual(pop["max"], 2800000.0)

    def test_text_column_top_values(self):
        city = profile_csv(SAMPLE)["column_profiles"][0]
        self.assertEqual(city["type"], "text")
        self.assertEqual(city["unique"], 3)
        self.assertEqual(city["top_values"][0], {"value": "Taipei", "count": 2})

    def test_quoted_commas_and_empty_input(self):
        result = profile_csv('name,note\n"Smith, John","hello, world"\n')
        self.assertEqual(result["rows"], 1)
        self.assertEqual(result["column_profiles"][0]["unique"], 1)
        self.assertEqual(profile_csv("")["rows"], 0)

    def test_ragged_rows_are_padded(self):
        result = profile_csv("a,b,c\n1,2\n3,4,5\n")
        self.assertEqual(result["column_profiles"][2]["missing"], 1)


if __name__ == "__main__":
    unittest.main()
