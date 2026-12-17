MENU = {
    "tea": 2.00,
    "coffee": 3.00,
    "sandwich": 6.00,
}


def greeting():
    return "Hi there, what can I get you?"


def total(items):
    amount = sum(MENU[item] for item in items)
    return amount


def print_receipt(items):
    print(greeting())
    for item in items:
        print(f"{item:<10}{MENU[item]:>6.2f}")
    print(f"{'total':<10}{total(items):>6.2f}")


if __name__ == "__main__":
    print_receipt(["coffee", "sandwich"])
