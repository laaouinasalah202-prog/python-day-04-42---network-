import sys


def connect():
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
    print("Input Stream active. Enter archivist ID: ", end="")
    Id = input()
    print("Input Stream active. Enter status report: ", end="")
    status = input()
    print("\n{[}STANDARD{]} Archive status from ", end="", file=sys.stdout)
    print(f"{Id}: {status}", file=sys.stdout)
    print("{[}ALERT{]} System diagnostic: Communication "
          "channels verified", file=sys.stderr)
    print("{[}STANDARD{]} Data transmission complete\n", file=sys.stdout)
    print("Three-channel communication test successful.")


connect()
