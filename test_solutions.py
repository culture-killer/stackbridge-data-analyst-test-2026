import unittest

from solutions import is_isomorphic, missing_number, prime_factors


class StackBridgePythonSolutionsTests(unittest.TestCase):
    def test_isomorphic_strings(self) -> None:
        self.assertTrue(is_isomorphic("egg", "add"))
        self.assertTrue(is_isomorphic("paper", "title"))
        self.assertFalse(is_isomorphic("foo", "bar"))
        self.assertFalse(is_isomorphic("ab", "aa"))
        self.assertFalse(is_isomorphic("ab", "abc"))

    def test_missing_number(self) -> None:
        self.assertEqual(missing_number([3, 1, 5, 2]), 4)
        self.assertEqual(missing_number([2, 3, 4]), 1)
        self.assertEqual(missing_number([1, 2, 3]), 4)

    def test_prime_factors(self) -> None:
        self.assertEqual(prime_factors(1), [])
        self.assertEqual(prime_factors(2), [2])
        self.assertEqual(prime_factors(84), [2, 2, 3, 7])
        self.assertEqual(prime_factors(97), [97])


if __name__ == "__main__":
    unittest.main()
