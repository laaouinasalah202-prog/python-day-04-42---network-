
def put_txt():
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    file_name = "new_discovery.txt"
    print("Initializing new storage unit: new_discovery.txt")
    f = open(file_name, "w")
    print("Storage unit created successfully...\n")

    print("Inscribing preservation data...")
    f.write("{[}ENTRY 001{]} New quantum algorithm discovered\n"
            "{[}ENTRY 002{]} Efficiency increased by 347%\n"
            "{[}ENTRY 003{]} Archived by Data Archivist trainee\n")
    print("[ENTRY 001] New quantum algorithm discovered")
    print("[ENTRY 002] Efficiency increased by 347%")
    print("[ENTRY 003] Archived by Data Archivist trainee\n")

    f.close()
    print("Data inscription complete. Storage unit sealed.")
    print(f"Archive {file_name} ready for long-term preservation.")


put_txt()
