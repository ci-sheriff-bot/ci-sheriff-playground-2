import unittest

from parser import parse_int_list


class TestParseIntList(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(parse_int_list(""), [])

    def test_whitespace(self):
        self.assertEqual(parse_int_list(" 1, 2 ,3 "), [1, 2, 3])

    def test_trailing_comma(self):
        self.assertEqual(parse_int_list("1,2,"), [1, 2])

    def test_invalid_token(self):
        with self.assertRaises(ValueError):
            parse_int_list("1, two, 3")


if __name__ == "__main__":
    unittest.main()
