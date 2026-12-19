# -*- coding: utf-8 -*-
"""KeyWeaver 密码生成核心的基础测试。"""

import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from password_generation import PasswordGenerator


class PasswordGeneratorTests(unittest.TestCase):
    def test_length_and_digits_only(self):
        password = PasswordGenerator(base_length=16, char_types=["digits"]).generate_password("seed")
        self.assertEqual(len(password), 16)
        self.assertTrue(password.isdigit())

    def test_length_with_all_charsets(self):
        password = PasswordGenerator(base_length=24).generate_password("seed")
        self.assertEqual(len(password), 24)

    def test_lowercase_and_digits(self):
        password = PasswordGenerator(base_length=12, char_types=["lowercase", "digits"]).generate_password("seed")
        self.assertEqual(len(password), 12)
        self.assertTrue(all(ch in "abcdefghijklmnopqrstuvwxyz0123456789" for ch in password))


if __name__ == "__main__":
    unittest.main()
