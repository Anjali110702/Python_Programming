# Log Analyzer
# This script analyzes log files and extracts useful information such as error messages, warnings, and other relevant data. 
# Supported log types: errors, warnings, info, search, all
lines = []
counter={"ERROR":0, "WARNING":0, "INFO":0}

# Read log file into lines list
try:
    with open("serverfile.log", "r") as file:
        lines = file.readlines()
        # Check if the log file is empty
        if not lines:
            print("Log file is empty.")
            exit()
        for line in lines:
            parts = line.split(" ", 3)
            if "ERROR" in parts[2]:
                counter["ERROR"] += 1
            if "WARNING" in parts[2]:
                counter["WARNING"] += 1
            if "INFO" in parts[2]:
                counter["INFO"] += 1
except FileNotFoundError:
    print("Log file not found.")
    exit()

# Prompt user for log type and display corresponding logs
choice = input("Enter log type (errors, warnings, info, search and all): ")
match(choice):
    # Display logs based on user choice
    case "errors":
        for line in lines:
            parts = line.split(" ", 3)  # Split line into timestamp, log level, and message
            if "ERROR" in parts[2]:
                print(line.strip())
    case "warnings":
        for line in lines:
            parts = line.split(" ", 3)
            if "WARNING" in parts[2]:
                print(line.strip())
    case "info":
        for line in lines:
            parts = line.split(" ", 3)
            if "INFO" in parts[2]:
                print(line.strip())
    case "all":
        for line in lines:
            print(line.strip())
    case "search":
        keyword = input("Enter keyword to search: ")
        for line in lines:
            if keyword.lower() in line.lower():
                print(line.strip())
    case _:
        print("Log Analyzer: Invalid Choice")

# Display summary of log analysis
print("**********LOG ANALYZER************")
print("Total logs:", len(lines))
print("Total errors:", counter["ERROR"])
print("Total warnings:", counter["WARNING"])
print("Total info:", counter["INFO"])
print("************************************")
print("Error Messages:")
for line in lines:
    parts = line.split(" ", 3)
    if "ERROR" in parts[2]:
        print(line.strip())

print("Most Appearing Log type is:")    
most_appearing = max(counter["ERROR"], counter["WARNING"], counter["INFO"])
for log_type, count in counter.items():
    if count == most_appearing:
        print(log_type)

#Caluculate Error Percentage
error_percentage = (counter["ERROR"] / len(lines)) * 100 if lines else 0
print("Error Percentage:", error_percentage, "%")
