with open("logs.txt", "r") as file:
    logs = file.readlines()

info_count = 0
warning_count = 0
error_count = 0

for line in logs:

    if "INFO" in line:
        info_count += 1

    elif "WARNING" in line:
        warning_count += 1

    elif "ERROR" in line:
        error_count += 1

print(f"Total de linhas: {len(logs)}")
print(f"INFO: {info_count}")
print(f"WARNING: {warning_count}")
print(f"ERROR: {error_count}")