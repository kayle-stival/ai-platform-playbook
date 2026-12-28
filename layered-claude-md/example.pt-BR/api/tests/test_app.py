from src.app import total_cents


def test_total_is_an_integer_in_cents():
    assert total_cents([1050, 250]) == 1300
