import unittest
from src.nanoorbit_transforms import (
    is_valid_temp_celsius,
    kelvin_to_celsius,
    normalize_satellite_id,
)


class TestNanoOrbitTransforms(unittest.TestCase):
    def test_kelvin_to_celsius(self):
        self.assertEqual(kelvin_to_celsius(273.15), 0.0)
        self.assertIsNone(kelvin_to_celsius(-5.0))
        self.assertIsNone(kelvin_to_celsius(None))

    def test_normalize_satellite_id(self):
        self.assertEqual(normalize_satellite_id("no_1"), "NO-01")
        self.assertEqual(normalize_satellite_id(" NO-12 "), "NO-12")
        self.assertIsNone(normalize_satellite_id(""))

    def test_is_valid_temp_celsius(self):
        self.assertTrue(is_valid_temp_celsius(22.5))
        self.assertFalse(is_valid_temp_celsius(250.0))
        self.assertFalse(is_valid_temp_celsius(None))


if __name__ == "__main__":
    unittest.main()
