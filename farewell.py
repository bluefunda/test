import sys


def farewell(name: str) -> str:
    return f"Goodbye, {name}!"


if __name__ == "__main__":
    print(farewell(sys.argv[1] if len(sys.argv) > 1 else "World"))
