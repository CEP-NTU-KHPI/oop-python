from str_to_list import str_to_list
import unittest
import inspect

class TestClass(unittest.TestCase):
    def setUp(self):
        self.__result = ["12","45","67"]
        self.__good_str = "12\t45\t67"
        self.__missing_tab = "12\t45t67"
        self.__incomplete_str = "12\t45"
        self.__wrong_fmt = "\t45\t64"
        self.log()

    def tearDown(self):
        # автоматично виконується після тесту
        self.log()

    def test_good_data(self):
        self.log()
        self.assertEqual(str_to_list(self.__good_str), self.__result)

    def test_missing_tab(self):
        self.log()
        self.assertIsNone(str_to_list(self.__missing_tab))

    def test_incomplete_data(self):
        self.log()
        self.assertIsNone(str_to_list(self.__incomplete_str))

    def test_wrong_format(self):
        self.log()
        self.assertIsNone(str_to_list(self.__wrong_fmt))

    def log(self):
        prev_frame = inspect.currentframe().f_back
        cls = prev_frame.f_locals["self"].__class__.__name__
        method = prev_frame.f_code.co_name
        print(f"{cls}::{method}")


if __name__ == "__main__":
    unittest.main()
