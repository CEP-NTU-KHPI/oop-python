from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "t03"))
from str_to_list import str_to_list


def test_good_data():
    assert str_to_list("12\t45\t67") == ["12","45","67"]

def test_missing_tab():
    assert str_to_list("12\t45t67") is None

def test_incomplete_data():
    assert str_to_list("12\t45") is None

def test_wrong_format():
    assert str_to_list("\t45\t64") is None


def test_empty_field():
    assert str_to_list("12\t\t67") is None
    assert str_to_list("12\t45\t") is None


if __name__ == "__main__":
    test_good_data()
    test_missing_tab()
    test_incomplete_data()
    test_wrong_format()
    test_empty_field()
