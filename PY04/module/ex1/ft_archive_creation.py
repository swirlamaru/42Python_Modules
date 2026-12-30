import sys
import typing


def retrieve_file_content(file_name: str) -> None:
    try:
        print(f"Accessing file \"{file_name}\"")
        io = open(file_name)
    except FileNotFoundError as e:
        print("Error opening file \"{file_name}\": [Errno ", end="")
        print(f"{e.errno}] {e.strerror}")
        return
    except PermissionError as e:
        print("Error opening file \"{file_name}\": [Errno ", end="")
        print(f"{e.errno}] {e.strerror}")
        return
    except IsADirectoryError as e:
        print("Error opening file \"{file_name}\": [Errno ", end="")
        print(f"{e.errno}] {e.strerror}")
        return
    try:
        content = io.read()
        print(f"---\n\n{content}\n\n---")
        io.close()
        print(f"File \"{sys.argv[1]}\" closed.")
    except OSError:
        print(f"Error closing file: \"{sys.argv[1]}\" ", end="")
        print("\n", end="")
    except UnicodeDecodeError:
        print(f"Error closing file: \"{sys.argv[1]}\"", end="")
        print(" Program does not read .pdf files")
        print("\n", end="")
    return


if __name__ == "__main__":
    if (len(sys.argv) == 2):
        print("=== Cyber Archives Recovery ===")
        retrieve_file_content(sys.argv[1])
    else:
        print("Usage: ft_ancient_text.py <file>")
