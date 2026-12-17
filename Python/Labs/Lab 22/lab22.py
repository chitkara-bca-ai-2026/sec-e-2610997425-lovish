import os

FILENAME = "report.txt"

if not os.path.exists(FILENAME):
    with open(FILENAME, "w") as f:
        f.write("Annual Technology and AI Progress Report.\n")
        f.write("The adoption of Artificial Intelligence accelerated across business units.\n")
        f.write("AI algorithms improved diagnostic accuracy in healthcare operations.\n")
        f.write("Data engineering pipelines were upgraded to support real-time data streaming.\n")
        f.write("The company plans further investments in AI research and machine learning.\n")

def search_keyword(filename, keyword):
    if not os.path.exists(filename):
        print("Error: File not found.")
        return

    print("--- Search Results for '" + keyword + "' ---")
    total_occurrences = 0
    key_lower = keyword.lower()

    with open(filename, "r") as f:
        for line_num, line in enumerate(f, start=1):
            clean_line = line.rstrip("\n")
            if key_lower in clean_line.lower():
                count = clean_line.lower().count(key_lower)
                total_occurrences += count
                match_word = "match" if count == 1 else "matches"
                print("Line  " + str(line_num) + " (" + str(count) + " " + match_word + "): " + clean_line)

    if total_occurrences > 0:
        print("\n[FOUND] Total occurrences of '" + keyword + "': " + str(total_occurrences))
    else:
        print("No occurrences of '" + keyword + "' found.")

def display_document(filename):
    if not os.path.exists(filename):
        print("Error: File not found.")
        return

    print("--- Full Report Document (" + filename + ") ---")
    with open(filename, "r") as f:
        for line_num, line in enumerate(f, start=1):
            print(str(line_num) + " | " + line.rstrip("\n"))

def main():
    print("=========================================")
    print("         KEYWORD SEARCH UTILITY")
    print("=========================================")

    while True:
        print("\nSelect an operation:")
        print("1. Search Keyword in Document")
        print("2. View Full Document")
        print("3. Exit")

        choice = input("\nEnter choice (1-3): ").strip()

        if choice == "1":
            keyword = input("Enter keyword to search: ").strip()
            if keyword:
                search_keyword(FILENAME, keyword)
            else:
                print("Error: Keyword cannot be empty.")

        elif choice == "2":
            display_document(FILENAME)

        elif choice == "3":
            print("Thank you for using Keyword Search Utility. Goodbye!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 3.")

if __name__ == "__main__":
    main()
