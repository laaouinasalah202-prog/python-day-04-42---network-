

def vault_security():
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
    print("Initiating secure vault access...")
    print("Vault connection established with failsafe protocols\n")

    with open("read.txt", "r") as f:
        print("SECURE EXTRACTION:")
        print("{[}CLASSIFIED{]} Quantum encryption keys recovered")
        data = f.read()
        print("{[}CLASSIFIED{]} Archive integrity: 100%\n")

    with open("write.txt", "w") as f:
        print("SECURE PRESERVATION:")
        f.write(data)
        print("{[}CLASSIFIED{]} New security protocols archived")

    print("Vault automatically sealed upon completion\n")
    print("All vault operations completed with maximum security.")


vault_security()
