import sys
from pathlib import Path
from colorama import init, Fore, Style

def print_directory_structure(path: Path, indent: str = ""):
    "Recursion: Folder(blue), file(green), error(red)"

    try:
        for item in path.iterdir():
            if item.is_dir():
                print(f"{indent}{Fore.BLUE}{item.name}/{Style.RESET_ALL}")
                print_directory_structure(item, indent + "    ")
            else:
                print(f"{indent}{Fore.GREEN}{item.name}{Style.RESET_ALL}")
    except PermissionError:
        print(f"{indent}{Fore.RED}[Access denied to] {path}{Style.RESET_ALL}")


def main():
    if len(sys.argv) < 2:
        print(f"{Fore.RED}Error: no directory path specified.{Style.RESET_ALL}")
        print("Usage: python hw03.py /path/to/directory")
        sys.exit(1)

    dir_path = Path(sys.argv[1])

    if not dir_path.exists():
        print(f"{Fore.RED}Error: path '{dir_path}' does not exist.{Style.RESET_ALL}")
        sys.exit(1)

    if not dir_path.is_dir():
        print(f"{Fore.RED}Error: path '{dir_path}' is not a directory.{Style.RESET_ALL}")
        sys.exit(1)

    print(f"{Fore.YELLOW}Directory structure: {dir_path}{Style.RESET_ALL}\n")
    print_directory_structure(dir_path)

if __name__ == "__main__":
    main()
