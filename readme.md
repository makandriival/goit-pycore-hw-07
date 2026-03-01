# Address Book Bot

Step-by-step guide for a user who just cloned this repository.

## 1) Clone the repository

```bash
git clone <your-repo-url>
cd goit-pycore-hw-07
```

## 2) Check Python version

Use Python 3.10+.

```bash
python --version
```

## 3) Create and activate virtual environment (recommended)

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 4) Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 5) Start the bot

Cross-platform start command:

```bash
python -m bot
```

## 6) Basic commands inside bot

- `hello`
- `add <name> <phone>`
- `change <name> <old_phone> <new_phone>`
- `phone <name>`
- `add-birthday <name> <DD.MM.YYYY>`
- `show-birthday <name>`
- `birthdays`
- `all`
- `help`
- `exit`

## 7) Where data is stored

The bot saves contacts to:

`persistance/address_book.json`

## Troubleshooting

If `pip` command is not recognized, use:

```bash
python -m pip install -r requirements.txt
```

If `python -m bot` fails, run from repository root (same folder where `main.py` is located).
