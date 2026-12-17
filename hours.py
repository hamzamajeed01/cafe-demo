OPENS = 8
CLOSES = 17


def is_open(hour):
    return OPENS <= hour < CLOSES


if __name__ == "__main__":
    print(f"Open from {OPENS}:00 to {CLOSES}:00")
