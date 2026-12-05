"""Property-based fuzz tests for the restaurant bill parser."""

from hypothesis import given, strategies as st

from restaurant_bill_parser import clean_dish_name, parse_item_prices, split_amount


FUZZ_INPUTS = st.one_of(st.text(), st.none(), st.integers())


@given(FUZZ_INPUTS)
def test_clean_dish_name_no_crash(value):
    try:
        clean_dish_name(value)
    except Exception as error:  # Hypothesis reports the minimized input.
        assert False, f"clean_dish_name crashed with {value!r}: {error}"


@given(FUZZ_INPUTS)
def test_parse_item_prices_no_crash(value):
    try:
        parse_item_prices(value)
    except Exception as error:
        assert False, f"parse_item_prices crashed with {value!r}: {error}"


@given(FUZZ_INPUTS)
def test_split_amount_no_crash(value):
    try:
        split_amount(value)
    except Exception as error:
        assert False, f"split_amount crashed with {value!r}: {error}"


def test_clean_dish_name_removes_markers_and_trims():
    assert clean_dish_name("  *paneer #tikka~  ") == "Paneer Tikka"


def test_parse_item_prices_keeps_valid_whole_numbers():
    assert parse_item_prices("250, nope, 180, , 32.5, -4") == [250, 180, -4]


def test_split_amount_handles_valid_and_invalid_divisors():
    assert split_amount("1200 / 4") == 300
    assert split_amount("1200/0") == 0
    assert split_amount("not a bill") == 0
