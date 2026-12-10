import unittest
from python.digipin import encode, decode, normalize, format_display


class DigipinTests(unittest.TestCase):
    def test_cheenikkuzhi_known_location(self):
        code = encode(9.8932350, 76.8392972)
        self.assertEqual(code, "MC6P74P7C8")
        self.assertEqual(format_display(code), "MC6 P74P 7C8")

    def test_decode_returns_cell_centre(self):
        code = encode(9.8932350, 76.8392972)
        centre_lat, centre_lon = decode(code)
        self.assertAlmostEqual(centre_lat, 9.8932350, places=4)
        self.assertAlmostEqual(centre_lon, 76.8392972, places=4)

    def test_normalize_legacy_user_format(self):
        self.assertEqual(normalize("MC6-P74-P7C8"), "MC6P74P7C8")

    def test_outside_india_post_bounds(self):
        with self.assertRaises(ValueError):
            encode(40.0, 76.0)

    def test_invalid_code(self):
        with self.assertRaises(ValueError):
            decode("ABCDEFGHIJ")


if __name__ == "__main__":
    unittest.main()
