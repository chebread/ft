from os import path

from colorama import Fore, Style


def print_path(current_path, path_to_print):
    short_path = path.normpath(path_to_print)
    prefix = path.join(current_path, '')
    if path.normcase(short_path).startswith(path.normcase(prefix)):
        short_path = short_path[len(prefix):]

    directory, filename = path.split(short_path)
    if directory:
        directory = path.join(directory, '')
        print(f"{Style.BRIGHT}{Fore.CYAN}{directory}{Style.RESET_ALL}{filename}")
    else:
        print(filename)
