import unittest
from unittest import mock
from io import StringIO


def input_data() -> int:
    return int(input("Input integer value: "))

def input_smth() -> None:
    smth = input("Input value: ")
    print(f"You entered: {smth}")

class TestClass(unittest.TestCase):

    def test_input_1(self):
        with mock.patch('builtins.input', return_value="5"):
            self.assertEqual(input_data(), 5)

    def test_input_2(self):
        with mock.patch('builtins.input', return_value="5"),\
            mock.patch('builtins.print') as mock_print:
            input_smth()
            mock_print.assert_called_with("You entered: 5")

    def test_input_3(self):
        with mock.patch('builtins.input', return_value="5"),\
            mock.patch('sys.stdout', new = StringIO()) as fake_out:
            input_smth()
            self.assertEqual(fake_out.getvalue().strip(), "You entered: 5")

if __name__ == "__main__":
    unittest.main()
