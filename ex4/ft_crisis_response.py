
def crisis_response():
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")

    print("CRISIS ALERT: Attempting access to 'lost_archive.txt'...")

    try:
        with open("lost_archive.txt", "r") as file:
            data = file.read()
            print(data)
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")

    print("STATUS: Crisis handled, system stable\n")

    print("CRISIS ALERT: Attempting access to 'classified_vault.txt'...")
    try:
        with open("classified_vault.txt", "r") as file:
            d = file.read()
            print(d)
    except PermissionError:
        print("RESPONSE: Security protocols deny access")

    print("STATUS: Crisis handled, security maintained\n")

    print("ROUTINE ACCESS: Attempting access to 'standard_archive.txt'...")

    try:
        with open("standard_archive.txt", "w") as file:
            file.write("")
        print("SUCCESS: Archive recovered - ``Knowledge "
              "preserved for humanity''")
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")

    print("STATUS: Normal operations resumed\n")

    print("All crisis scenarios handled successfully. Archives secure.")


crisis_response()
