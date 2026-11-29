"""PROCESS layer: password generation logic (no input/print).

Design choices (from the DecodeLabs Project 3 kit):
- `string` module for character pools (no hand-typed alphabets)
- `secrets` module (cryptographically secure) instead of `random`
- `''.join(list)` instead of `password += char` (O(N) instead of O(N^2))
- Entropy: E = L * log2(R)
- NIST SP 800-63-4: prefer length; support up to 64 characters
"""
import math
import secrets
import string

MIN_LENGTH = 8            # project goal example
RECOMMENDED_LENGTH = 15   # NIST high-security guidance
MAX_LENGTH = 64           # systems must allow at least 64 characters


def validate_length(value):
    """Convert user input to a valid password length or raise ValueError."""
    try:
        length = int(str(value).strip())
    except (TypeError, ValueError):
        raise ValueError("Length must be a whole number, e.g. 16.") from None
    if length < MIN_LENGTH:
        raise ValueError(f"Length must be at least {MIN_LENGTH}.")
    if length > MAX_LENGTH:
        raise ValueError(f"Length must be at most {MAX_LENGTH}.")
    return length


def build_pools(use_symbols=False):
    """Return the list of character pools that must be represented."""
    pools = [string.ascii_lowercase, string.ascii_uppercase, string.digits]
    if use_symbols:
        pools.append(string.punctuation)
    return pools


def generate_password(length=RECOMMENDED_LENGTH, use_symbols=False):
    """Generate a secure random password.

    Guarantees at least one lowercase, one uppercase and one digit
    (plus one symbol if `use_symbols` is True).
    """
    length = validate_length(length)
    pools = build_pools(use_symbols)
    all_chars = "".join(pools)

    # one guaranteed character from every pool, the rest from the full pool
    chars = [secrets.choice(pool) for pool in pools]
    chars += [secrets.choice(all_chars) for _ in range(length - len(chars))]

    # shuffle so the guaranteed characters are not always at the start
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def calculate_entropy(length, pool_size):
    """E = L * log2(R), in bits."""
    return length * math.log2(pool_size)


def pool_size(use_symbols=False):
    return len("".join(build_pools(use_symbols)))


def describe_strength(entropy_bits):
    if entropy_bits < 50:
        return "Weak"
    if entropy_bits < 75:
        return "Fair"
    if entropy_bits < 100:
        return "Strong"
    return "Very strong"
