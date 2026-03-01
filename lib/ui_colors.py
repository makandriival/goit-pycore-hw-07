from colorama import Fore, Style, init

COLOR_MESSAGE = Fore.CYAN
COLOR_COMMAND = Fore.YELLOW
COLOR_ARG = Fore.GREEN
COLOR_ERROR = Fore.RED
COLOR_NOTE = Fore.MAGENTA


def init_colors():
    init(autoreset=False)


def colored(text, color):
    return f"{color}{text}{Style.RESET_ALL}"
