# Random Password Generator (Python)

**DecodeLabs Industrial Training Kit, Batch 2026 - Python Programming, Project 3**

A command-line tool that asks for a password length and generates a random,
complex password from letters and numbers (special characters optional).
It also shows the password's entropy in bits and a strength label.

## Features
- Uses the `string` module for character pools (no hand-typed alphabets)
- Uses the `secrets` module (cryptographically secure) instead of `random`
- Builds the password with `''.join(list)` (linear time, no `+=` in a loop)
- Guarantees at least one lowercase, uppercase and digit (and a symbol if enabled)
- Strict input validation (length 8-64, numbers only) with retry loop
- Entropy calculation: `E = L * log2(R)`
- NIST SP 800-63-4 aware: recommends 15+ characters, supports up to 64
- Interactive mode and command-line flags
- Unit tests

## Project structure
```
password-generator-python/
├── main.py              # entry point
├── passgen/
│   ├── generator.py     # process: generation + entropy logic
│   └── cli.py           # input / output
├── tests/
│   └── test_generator.py
├── .gitignore
├── LICENSE
└── README.md
```

## Run
Requires Python 3.8+ (no external packages).

Interactive:
```bash
python main.py
```

With options:
```bash
python main.py --length 16
python main.py -l 20 --symbols
python main.py -l 16 -s -n 5      # 5 passwords
```

## Example
```
=== Random Password Generator ===
Enter password length (8-64, recommended 15+): 16
Include special characters (@, #, $ ...)? [y/N]: y

Password : k#9Tq!mZ2v@Lw7Xe
Length   : 16
Entropy  : 104.9 bits (Very strong)
```

## Test
```bash
python -m unittest discover -s tests -v
```

## Why `secrets` and not `random`?
`random` uses the Mersenne Twister, a deterministic generator whose output can be
predicted if the seed is known. `secrets` uses the operating system's secure
entropy source, which is the correct choice for passwords and tokens.

## Upload to GitHub
```bash
git init
git add .
git commit -m "Add Random Password Generator project"
git branch -M main
git remote add origin https://github.com/<your-username>/password-generator-python.git
git push -u origin main
```
