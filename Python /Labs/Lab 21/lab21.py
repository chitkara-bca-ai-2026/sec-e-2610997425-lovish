import os

FILENAME = "document.txt"

if not os.path.exists(FILENAME):
    with open(FILENAME, "w") as f:
        f.write("Artificial Intelligence is transforming modern industries.\n")
        f.write("Python provides powerful libraries for text processing and data analysis.\n")
        f.write("Developers use file handling to store and retrieve persistent records.\n")
        f.write("Modular programming ensures code is clean, reusable, and easy to maintain.\n")

def get_document_statistics(filename):
    if not os.path.exists(filename):
        return (0, 0, 0)
    with open(filename, "r") as f:
        content = f.read()
        lines = content.splitlines()
        line_count = len(lines)
        word_count = len(content.split())
        char_count = len(content)
    return (line_count, word_count, char_count)

def display_document(filename):
    if not os.path.exists(filename):
        print("Error: File not found.")
        return
    print("--- Document Preview (" + filename + ") ---")
    with open(filename, "r") as f:
        lines = f.readlines()
        for i in range(len(lines)):
            print(str(i + 1) + " | " + lines[i].rstrip("\n"))

def main():
    print("=========================================")
    print("       DOCUMENT STATISTICS ANALYZER")
    print("=========================================")

    while True:
        print("\nSelect an operation:")
        print("1. Calculate Document Statistics")
        print("2. Display Document Content")
        print("3. Exit")

        choice = input("\nEnter choice (1-3): ").strip()

        if choice == "1":
            lines, words, chars = get_document_statistics(FILENAME)
            print("============== DOCUMENT REPORT ==============")
            print("Target File      : " + FILENAME)
            print("Total Lines      : " + str(lines))
            print("Total Words      : " + str(words))
            print("Total Characters : " + str(chars))
            print("=============================================")

        elif choice == "2":
            display_document(FILENAME)

        elif choice == "3":
            print("Thank you for using Document Statistics Analyzer. Goodbye!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 3.")

if __name__ == "__main__":
    main()
