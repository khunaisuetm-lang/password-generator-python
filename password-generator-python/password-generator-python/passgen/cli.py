"""INPUT / OUTPUT layer: talks to the user."""
import argparse

from .generator import (
    MAX_LENGTH,
    MIN_LENGTH,
    RECOMMENDED_LENGTH,
    calculate_entropy,
    describe_strength,
    generate_password,
    pool_size,
    validate_length,
)


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Secure random password generator")
    parser.add_argument("-l", "--length", help=f"password length ({MIN_LENGTH}-{MAX_LENGTH})")
    parser.add_argument("-s", "--symbols", action="store_true", help="include special characters (@, #, $ ...)")
    parser.add_argument("-n", "--count", type=int, default=1, help="how many passwords to generate")
    return parser.parse_args(argv)


def ask_length():
    """Keep asking until the user enters a valid length."""
    while True:
        raw = input(f"Enter password length ({MIN_LENGTH}-{MAX_LENGTH}, recommended {RECOMMENDED_LENGTH}+): ")
        try:
            return validate_length(raw)
        except ValueError as err:
            print(f"Error: {err}")


def ask_symbols():
    answer = input("Include special characters (@, #, $ ...)? [y/N]: ").strip().lower()
    return answer in ("y", "yes")


def show_result(length, use_symbols, count=1):
    bits = calculate_entropy(length, pool_size(use_symbols))
    print()
    for _ in range(max(count, 1)):
        print(f"Password : {generate_password(length, use_symbols)}")
    print(f"Length   : {length}")
    print(f"Entropy  : {bits:.1f} bits ({describe_strength(bits)})")
    if length < RECOMMENDED_LENGTH:
        print(f"Tip      : NIST recommends {RECOMMENDED_LENGTH}+ characters for high-security use.")


def run(argv=None):
    args = parse_args(argv)
    try:
        if args.length is not None:
            length = validate_length(args.length)
            use_symbols = args.symbols
        else:
            print("=== Random Password Generator ===")
            length = ask_length()
            use_symbols = args.symbols or ask_symbols()
    except ValueError as err:
        print(f"Error: {err}")
        return 1
    show_result(length, use_symbols, args.count)
    return 0
