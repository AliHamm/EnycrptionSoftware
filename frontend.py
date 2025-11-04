#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

# Adjust this if you're on Windows
EXECUTABLE = "./crypto_tool"      # or "crypto_tool.exe"


class Style:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    GREEN = "\033[32m"
    RED = "\033[31m"
    CYAN = "\033[36m"
    YELLOW = "\033[33m"


def supports_color() -> bool:
    return sys.stdout.isatty()


def c(text: str, color: str) -> str:
    if not supports_color():
        return text
    return f"{color}{text}{Style.RESET}"


def run_crypto(mode: str, input_file: str, output_file: str, key: int) -> None:
    cmd = [EXECUTABLE, mode, input_file, output_file, str(key)]

    print(c("\nRunning encryption tool...", Style.CYAN))
    print(c(f"       Command: {' '.join(cmd)}", Style.DIM))

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=False
        )
    except FileNotFoundError:
        print(c(f"Executable not found: {EXECUTABLE}", Style.RED))
        return

    if result.stdout:
        print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, end="")

    if result.returncode == 0:
        print(c("Operation completed successfully.\n", Style.GREEN))
    else:
        print(c(f"Operation failed (exit code {result.returncode}).\n", Style.RED))


def print_banner() -> None:
    title = "Crypto File Tool (Python Frontend)"
    line = "=" * len(title)
    print(c(line, Style.CYAN))
    print(c(title, Style.BOLD))
    print(c(line + "\n", Style.CYAN))


def print_menu() -> None:
    print("Please choose an option:")
    print("  1) Encrypt file")
    print("  2) Decrypt file")
    print("  0) Exit")


def read_int(prompt: str) -> int:
    while True:
        s = input(prompt).strip()
        if s.lower() in ("q", "quit"):
            raise KeyboardInterrupt
        try:
            return int(s)
        except ValueError:
            print(c("Please enter a valid integer.", Style.YELLOW))


def read_path(prompt: str) -> str:
    while True:
        path_str = input(prompt).strip().strip('"')
        if not path_str:
            print(c("Path cannot be empty.", Style.YELLOW))
            continue
        path = Path(path_str)
        return str(path)


def main() -> None:
    print_banner()

    if not Path(EXECUTABLE).exists():
        print(c(f"C++ executable not found at: {EXECUTABLE}", Style.RED))
        print("        Please compile your C++ program and update EXECUTABLE if needed.\n")
        sys.exit(1)

    try:
        while True:
            print_menu()
            choice = input("Enter your choice (0/1/2): ").strip()

            if choice == "0":
                print(c("\nGoodbye!", Style.CYAN))
                break
            elif choice not in ("1", "2"):
                print(c("Invalid option. Please choose 0, 1, or 2.\n", Style.YELLOW))
                continue

            mode = "encrypt" if choice == "1" else "decrypt"
            print(c(f"\nSelected mode: {mode.upper()}", Style.BOLD))

            key = read_int("Enter key (integer, or 'q' to quit): ")

            input_file = read_path("Enter input file path: ")
            if not Path(input_file).is_file():
                print(c("Input file does not exist. Please try again.\n", Style.YELLOW))
                continue

            output_file = read_path("Enter output file path: ")

            run_crypto(mode, input_file, output_file, key)

    except KeyboardInterrupt:
        print(c("\n\n Operation cancelled by user. Exiting.", Style.CYAN))


if __name__ == "__main__":
    main()
