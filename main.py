# Read the log file
# Check each line for the word ERROR
# Write error lines to a new file
# Count total errors


error_count = 0

with open("server_log.txt", "r") as file:
    lines = file.readlines()

with open("errors_only.txt", "w") as error_file:
    for line in lines:
        if "ERROR" in line:
            error_file.write(line)
            error_count += 1

print("Number of errors found:", error_count)
