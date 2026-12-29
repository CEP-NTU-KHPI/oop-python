import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "t02"))
from lift import Lift


class LiftTest(unittest.TestCase):
    def test_doors(self):
        lift = Lift(250)
        lift.call(5)
        lift.open()
        lift.close()
        self.assertIn("1 поверсі", str(lift))

    def test_overload(self):
        lift = Lift(250)
        lift.call(5)
        lift.load(300)
        lift.up()
        self.assertIn("1 поверсі", str(lift))
        self.assertIn("300 кг", str(lift))
        lift.load(250)
        lift.up()
        self.assertIn("5 поверсі", str(lift))


if __name__ == "__main__":
    unittest.main()
