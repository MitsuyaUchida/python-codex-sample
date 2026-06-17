import pytest

from app import add, subtract


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (2, 3, 5),
        (-2, -3, -5),
        (-2, 3, 1),
        (0, 0, 0),
        (0, 5, 5),
        (1.5, 2.25, 3.75),
    ],
)
def test_add(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (5, 3, 2),
        (-2, -3, 1),
        (-2, 3, -5),
        (0, 0, 0),
        (0, 5, -5),
        (3.75, 2.25, 1.5),
    ],
)
def test_subtract(a, b, expected):
    assert subtract(a, b) == expected
