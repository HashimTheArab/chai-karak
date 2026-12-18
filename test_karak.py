import csv
import io
import unittest

import karak


class KarakBench(unittest.TestCase):
    def test_house_recipe(self):
        self.assertEqual(
            karak.brew(2),
            {
                "Water (ml)": 260,
                "Assam CTC (g)": 7,
                "Evaporated milk (ml)": 100,
                "Sugar (g)": 24,
                "Green cardamom (pods)": 4,
                "Saffron (strands)": 0,
                "Target yield (ml)": 300,
            },
        )
        self.assertEqual(karak.brew(1, half=True)["Sugar (g)"], 6)
        self.assertEqual(karak.brew(3, saffron=True)["Saffron (strands)"], 6)

    def test_serving_order_and_unique_codes(self):
        for n in (1, 2, 5, 6, 450):
            rows = list(karak.panel(n))
            self.assertEqual(len(rows), n)
            self.assertEqual(len({v for row in rows for v in row[1:3]}), n * 2)
            first = sum(row[1] == row[3] for row in rows)
            self.assertLessEqual(abs(n - 2 * first), 1)

    def test_randomized_sheet_round_trip(self):
        file = io.StringIO()
        writer = csv.writer(file)
        writer.writerow(karak.FIELDS)
        for taster, a, b, house, _, _ in karak.panel(4):
            shop = a if b == house else b
            writer.writerow(
                [taster, a, b, house, [house, shop, "tie", house][taster - 1], ""]
            )
        file.seek(0)
        self.assertEqual(karak.score(file), {"house": 2, "shop": 1, "tie": 1})

    def test_no_silent_exclusions(self):
        header = ",".join(karak.FIELDS) + "\n"
        row = "1,318,742,318,742,\n"
        for invalid in (
            "",
            "1,000,742,742,000,",
            "1,012,322,322,012,",
            "1,318,742,318,742",
            row + row,
            row + "2,318,124,124,tie,",
            "1,318,318,318,318,",
            "1,318,742,318,,",
            "1,318,742,122,742,",
            "1,318,742,318,471,",
        ):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                karak.score(io.StringIO(header + invalid))
