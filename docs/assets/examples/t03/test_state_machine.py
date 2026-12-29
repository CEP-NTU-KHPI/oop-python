import inspect
import unittest

from state_machine import StateMachine, State

class TestMachineUnitTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls) -> None:
        """
        Фікстура setUpClass викликається
        один раз перед стартом тестів
        """
        print(f"{cls.__name__}::setUpClass.")

    @classmethod
    def tearDownClass(cls) -> None:
        """
        Фікстура tearDownClass викликається після тестів класу.
        """
        print(f"{cls.__name__}::tearDownClass")

    def setUp(self) -> None:
        """
        Фікстура setUp викликається перед кожним тестом.
        Створюємо екземпляр класу StateMachine.
        """
        self.sc = StateMachine()
        self.log()

    def tearDown(self) -> None:
        """
        Фікстура tearDown викликається після кожного тесту
        """
        self.log()

    def test_off(self):
        self.log()
        self.sc.off()
        self.assertEqual(self.sc.state, State.OFF)

    def test_on(self):
        self.log()
        self.sc.on()
        self.assertEqual(self.sc.state, State.ON)

    def test_initial(self):
        self.log()
        self.sc.on()
        self.assertEqual(self.sc.state, State.ON)
        self.sc.init()
        self.assertEqual(self.sc.state, State.INITIAL)

    def test_operate(self):
        self.log()
        self.sc.on()
        self.sc.init()
        self.sc.operate()
        self.assertEqual(self.sc.state, State.OPERATE)

    # Завдання для налагодження. Очікуємо AssertionError.
    def test_on_off_error(self):
        self.log()
        self.sc.on()
        self.sc.off()
        self.assertEqual(self.sc.state, State.ERROR)

    def log(self):
        prev_frame = inspect.currentframe().f_back
        cls = prev_frame.f_locals["self"].__class__.__name__
        method = prev_frame.f_code.co_name
        print(f"{cls}::{method}")

if __name__ == '__main__':
    unittest.main()
