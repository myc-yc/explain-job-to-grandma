"""Writes the one-line entry to output.txt and prints it."""

LINE = "Grandma, I read the shop's ledger all day, then tell the boss which dumplings nobody bought."

def main():
    with open("output.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
