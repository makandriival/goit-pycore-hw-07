from lib.ui_colors import (
    COLOR_ARG,
    COLOR_COMMAND,
    COLOR_ERROR,
    COLOR_MESSAGE,
    COLOR_NOTE,
    colored,
)

COMMAND_SPECS = {
    "hello": {"args": [], "desc": "Show greeting"},
    "add": {
        "args": [("name", "Contact name"), ("phone", "Phone (at least 10 digits)")],
        "desc": "Add phone to contact",
    },
    "change": {
        "args": [
            ("name", "Contact name"),
            ("old_phone", "Existing phone"),
            ("new_phone", "New phone (at least 10 digits)"),
        ],
        "desc": "Change existing phone",
    },
    "phone": {
        "args": [("name", "Contact name")],
        "desc": "Show contact phones",
    },
    "add-birthday": {
        "args": [("name", "Contact name"), ("birthday", "Date format DD.MM.YYYY")],
        "desc": "Set birthday for contact",
    },
    "show-birthday": {
        "args": [("name", "Contact name")],
        "desc": "Show contact birthday",
    },
    "birthdays": {"args": [], "desc": "Show birthdays in next 7 days"},
    "all": {"args": [], "desc": "Show all contacts"},
    "help": {"args": [], "desc": "Show commands and hints"},
    "close": {"args": [], "desc": "Exit bot"},
    "exit": {"args": [], "desc": "Exit bot"},
}


def format_usage(command):
    arg_specs = COMMAND_SPECS[command]["args"]
    if not arg_specs:
        return colored(command, COLOR_COMMAND)
    args = " ".join(colored(f"<{name}>", COLOR_ARG) for name, _ in arg_specs)
    return f"{colored(command, COLOR_COMMAND)} {args}"


def print_command_hints(command):
    print(f"{colored('Usage:', COLOR_MESSAGE)} {format_usage(command)}")
    for name, description in COMMAND_SPECS[command]["args"]:
        print(f"  {colored(name + ':', COLOR_ARG)} {colored(description, COLOR_NOTE)}")


def print_available_commands():
    print(colored("Available commands:", COLOR_MESSAGE))
    for command, spec in COMMAND_SPECS.items():
        print(f"  {colored(command, COLOR_COMMAND)} - {colored(spec['desc'], COLOR_NOTE)}")


def print_unknown_command(command):
    print(colored("Invalid command.", COLOR_ERROR))
    suggestions = [item for item in COMMAND_SPECS if item.startswith(command)]
    if suggestions:
        print(
            f"{colored('Maybe you meant:', COLOR_MESSAGE)} "
            + ", ".join(colored(item, COLOR_COMMAND) for item in suggestions)
        )
    else:
        print_available_commands()


def validate_args(command, args):
    expected_args = len(COMMAND_SPECS[command]["args"])
    if len(args) == expected_args:
        return True

    print(colored("Invalid number of arguments.", COLOR_ERROR))
    print_command_hints(command)
    return False
