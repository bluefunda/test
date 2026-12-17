import sys


def thanks(name: str) -> str:
    return f"Thank you, {name}!"


if __name__ == "__main__":
    print(thanks(sys.argv[1] if len(sys.argv) > 1 else "World"))
