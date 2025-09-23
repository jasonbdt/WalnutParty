import pytest
from walnut_party import first_substr


def test_with_valid_inputs():
    assert first_substr("animal", "n") == "nim"


def test_less_than_two_chars():
    assert first_substr("airplane", "n") is None


def test_word_not_contain_char():
    assert not first_substr("airplane", "x")


def test_with_empty_word():
    assert not first_substr("", "w")


def test_with_invalid_word():
    assert not first_substr(123, "i")


def test_with_invalid_char():
    assert not first_substr("animal", 3)


def test_short_word():
    assert not first_substr("god", "o")


pytest.main()
