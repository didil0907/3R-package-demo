import pytest

from example.demo_module import build_pyramid, hello_world


@pytest.mark.parametrize(
    "test_input, expected",
    [
        ("testing", "Hello world!: testing"),
        ("123", "Hello world!: 123"),
    ],
)
def test_hello_world(test_input, expected):
    assert hello_world(test_input) == expected


def test_build_pyramid_height_3():
    assert build_pyramid(3) == "  *\n ***\n******" 


def test_build_pyramid_invalid_height():
    with pytest.raises(ValueError, match="positive"):
        build_pyramid(-1)
