from pathlib import Path
from colorama import Fore, Style, init

from lib.helpers import parse_input
from lib.address_book import AddressBook
from lib.record import Record
from persistence.persistence import load_address_book, save_address_book

COLOR_MESSAGE = Fore.CYAN
COLOR_COMMAND = Fore.YELLOW
COLOR_ARG = Fore.GREEN
COLOR_ERROR = Fore.RED
COLOR_NOTE = Fore.MAGENTA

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


def colored(text, color):
    return f"{color}{text}{Style.RESET_ALL}"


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


def main():
    init(autoreset=False)
    contacts_file = Path(__file__).parent / "persistence" / "address_book.json"
    contacts_file.parent.mkdir(parents=True, exist_ok=True)
    try:
        book: AddressBook = load_address_book(contacts_file)
    except ValueError as e:
        print(colored(str(e), COLOR_ERROR))
        print(colored("Starting with an empty address book.", COLOR_MESSAGE))
        book = AddressBook()
    print(colored("Welcome to the assistant bot!", COLOR_MESSAGE))
    print_available_commands()

    while True:
        user_input = input(f"{colored('Enter a command', COLOR_MESSAGE)} ({colored('help', COLOR_COMMAND)}): ")
        command, args = parse_input(user_input)

        if not command:
            print(colored("Invalid command.", COLOR_ERROR))
            print_available_commands()
            continue

        if command in ["close", "exit"]:
            if not validate_args(command, args):
                continue
            print(colored("Good bye!", COLOR_MESSAGE))
            break

        if command == "hello":
            if not validate_args("hello", args):
                continue
            print(colored("How can I help you?", COLOR_MESSAGE))
        elif command == "help":
            if not validate_args("help", args):
                continue
            print_available_commands()
        elif command == "add":
            if not validate_args("add", args):
                continue

            name, phone = args[0], args[1]
            record = book.find(name)

            if record is None:
                record = Record(name)
                book.add_record(record)

            try:
                record.add_phone(phone)
                save_address_book(contacts_file, book)
                print(colored("Contact added.", COLOR_ARG))
            except ValueError as e:
                print(colored(str(e), COLOR_ERROR))
        elif command == "change":
            if not validate_args("change", args):
                continue

            name, old_phone, new_phone = args[0], args[1], args[2]
            record = book.find(name)

            if record is None:
                print(colored("Contact not found.", COLOR_ERROR))
                continue

            try:
                record.edit_phone(old_phone, new_phone)
                save_address_book(contacts_file, book)
                print(colored("Contact updated.", COLOR_ARG))
            except ValueError as e:
                print(colored(str(e), COLOR_ERROR))
        elif command == "phone":
            if not validate_args("phone", args):
                continue

            name = args[0]
            record = book.find(name)

            if record is None:
                print(colored("Contact not found.", COLOR_ERROR))
            else:
                phones = ", ".join(phone.value for phone in record.phones)
                print(colored(phones if phones else "No phones.", COLOR_MESSAGE))
        elif command == "add-birthday":
            if not validate_args("add-birthday", args):
                continue

            name, birthday = args[0], args[1]
            record = book.find(name)

            if record is None:
                print(colored("Contact not found.", COLOR_ERROR))
                continue

            try:
                record.add_birthday(birthday)
                save_address_book(contacts_file, book)
                print(colored("Birthday added.", COLOR_ARG))
            except ValueError as e:
                print(colored(str(e), COLOR_ERROR))
        elif command == "show-birthday":
            if not validate_args("show-birthday", args):
                continue

            name = args[0]
            record = book.find(name)

            if record is None:
                print(colored("Contact not found.", COLOR_ERROR))
            elif record.birthday is None:
                print(colored("Birthday not set.", COLOR_ERROR))
            else:
                print(colored(record.birthday.value.strftime("%d.%m.%Y"), COLOR_MESSAGE))
        elif command == "birthdays":
            if not validate_args("birthdays", args):
                continue
            upcoming_birthdays = book.get_upcoming_birthdays()
            if not upcoming_birthdays:
                print(colored("No birthdays in the next 7 days.", COLOR_MESSAGE))
            else:
                for item in upcoming_birthdays:
                    print(
                        f"{colored(item['name'], COLOR_COMMAND)}: "
                        f"{colored(item['congratulation_date'], COLOR_ARG)}"
                    )
        elif command == "all":
            if not validate_args("all", args):
                continue
            print(colored(str(book) if book.data else "No contacts saved.", COLOR_MESSAGE))
        else:
            print_unknown_command(command)

if __name__ == "__main__":
    main()
