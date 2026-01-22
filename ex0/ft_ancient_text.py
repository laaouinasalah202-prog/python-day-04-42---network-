def read_txt():
    file_name = "ancient_fragment.txt"
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")

    print(f"Accessing Storage Vault: {file_name}")
    print("Connection established...\n")
    f = open(file_name)
    a = f.read()
    print("RECOVERED DATA:")
    print(a)
    f.close()
    print("\nData recovery complete. Storage unit disconnected.")


read_txt()
