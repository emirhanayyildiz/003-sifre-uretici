# Python Password Generator

A small Tkinter desktop application that generates random passwords using Python's cryptographically secure `secrets` module.

## Features

- Generate passwords from 8 to 64 characters.
- Use uppercase and lowercase letters, digits and symbols.
- Use a cryptographically secure random source rather than the simulation-oriented `random` module.
- Keep the password-generation function independent of the desktop UI for testing.

## Requirements

- Python 3.10+
- Tkinter

## Run

```bash
python 003_sifre_uretici.py
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT. See [LICENSE](LICENSE).
