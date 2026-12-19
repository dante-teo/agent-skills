"""Run with python3 check.py path/to/refactored/pricing.py in a disposable test checkout."""
from pathlib import Path
import runpy
import sys
import unittest


def outcome(function, lines, member):
    try:
        return ("return", function(iter(lines), member=member))
    except Exception as error:
        return (type(error), error.args)


class PricingCompatibility(unittest.TestCase):
    def test_public_paths(self):
        for name in ("price", "receipt"):
            for member in (False, True):
                for sku in (None, 2, "GIFT-x", "x"):
                    for count in (1, -1):
                        with self.subTest(api=name, member=member, sku=sku, count=count):
                            rows = [("first", 99, 2), (sku, 101, count)]
                            expected = outcome(original[name], rows, member)
                            self.assertEqual(outcome(candidate[name], rows, member), expected)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    original = runpy.run_path(str(Path(__file__).with_name("pricing.py")))
    candidate = runpy.run_path(sys.argv.pop())
    unittest.main()
