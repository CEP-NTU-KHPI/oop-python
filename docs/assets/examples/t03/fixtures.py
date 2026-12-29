import unittest

class TestExample(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        """
        Фікстура setUpClass викликається 
        один раз перед стартом тестів класу.
        """


    @classmethod
    def tearDownClass(cls) -> None:
        """
        Фікстура tearDownClass викликається після тестів класу.
        """
    def setUp(self) -> None:
        """
        Фікстура setUp викликається перед кожним тестом.
        """

    def tearDown(self) -> None:
        """
        Фікстура tearDown викликається після кожного тесту
        """
