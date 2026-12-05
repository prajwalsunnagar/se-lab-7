"""Input parsing helpers for the restaurant bill lab.

The public functions deliberately return safe fallback values for malformed
input so callers can keep running and decide how to report invalid entries.
"""


def clean_dish_name(name):
    """Remove menu markers and title-case a dish name.

    Non-string values and blank strings produce an empty string.
    """
    if not isinstance(name, str):
        return ""

    for marker in ("*", "#", "~"):
        name = name.replace(marker, "")
    return name.strip().title()


def parse_item_prices(text):
    """Parse comma-separated whole-number prices, skipping invalid entries.

    Non-string input produces an empty list. Whitespace around valid prices is
    ignored; empty, decimal, or otherwise invalid entries are skipped.
    """
    if not isinstance(text, str):
        return []

    prices = []
    for part in text.split(","):
        try:
            prices.append(int(part.strip()))
        except (TypeError, ValueError):
            continue
    return prices


def split_amount(text):
    """Return the integer amount per person from ``TOTAL/PEOPLE``.

    Invalid input, a zero divisor, or non-string input produces 0.
    """
    if not isinstance(text, str):
        return 0

    try:
        total_text, people_text = text.split("/")
        total = int(total_text.strip())
        people = int(people_text.strip())
        if people == 0:
            return 0
        return total // people
    except (TypeError, ValueError):
        return 0


def main():
    print("==== Running clean_dish_name ====")
    value = input("Enter a dish name from the menu (e.g. *paneer tikka*): ")
    print("Dish name:", clean_dish_name(value))

    print("\n==== Running parse_item_prices ====")
    value = input("Enter item prices separated by commas (e.g. 250,180,320): ")
    print("Item prices:", parse_item_prices(value))

    print("\n==== Running split_amount ====")
    value = input("Enter the bill and number of people as TOTAL/PEOPLE (e.g. 1200/4): ")
    print("Each person pays:", split_amount(value))


if __name__ == "__main__":
    main()
