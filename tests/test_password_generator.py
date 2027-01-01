import unittest
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

spec = spec_from_file_location(
    "password_generator",
    Path(__file__).resolve().parents[1] / "003_sifre_uretici.py",
)
module = module_from_spec(spec)
spec.loader.exec_module(module)


class PasswordGeneratorTests(unittest.TestCase):
    def test_generated_password_has_requested_length(self):
        for length in (8, 16, 32, 64):
            with self.subTest(length=length):
                password = module.generate_password(length)
                self.assertEqual(len(password), length)

    def test_password_uses_allowed_character_set(self):
        allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*")
        password = module.generate_password(64)
        self.assertTrue(set(password).issubset(allowed))

    def test_rejects_invalid_lengths(self):
        for length in (0, 7, 65, -1, 16.5, True):
            with self.subTest(length=length):
                with self.assertRaises(ValueError):
                    module.generate_password(length)


if __name__ == "__main__":
    unittest.main()
