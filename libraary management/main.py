import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "books.json"


def load():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text())
    return []


def save(books):
    DATA_FILE.write_text(json.dumps(books, indent=2))


def show(books):
    if not books:
        print("No books yet.")
    for number, book in enumerate(books, start=1):
        status = f"borrowed by {book['borrower']}" if book["borrower"] else "available"
        print(f"{number}. {book['title']} by {book['author']} ({status})")


def add(books):
    title = input("Title: ").strip()
    author = input("Author: ").strip()
    if title and author:
        books.append({"title": title, "author": author, "borrower": None})
    else:
        print("Both fields are needed.")


def pick(books):
    show(books)
    choice = input("Book number: ")
    if choice.isdecimal() and 1 <= int(choice) <= len(books):
        return books[int(choice) - 1]
    print("No such book.")
    return None


def borrow(books):
    book = pick(books)
    if book is None:
        return
    if book["borrower"]:
        print("That book is already borrowed.")
    else:
        book["borrower"] = input("Borrower's name: ").strip() or None


def give_back(books):
    book = pick(books)
    if book:
        book["borrower"] = None


def search(books):
    word = input("Search: ").strip().lower()
    show([b for b in books
          if word in b["title"].lower() or word in b["author"].lower()])


def main():
    books = load()
    actions = {"1": show, "2": add, "3": borrow, "4": give_back, "5": search}
    while True:
        print("\n1 List  2 Add  3 Borrow  4 Return  5 Search  0 Quit")
        choice = input("> ").strip()
        if choice == "0":
            break
        if choice in actions:
            actions[choice](books)
            save(books)
        else:
            print("Pick a number from the menu.")


if __name__ == "__main__":
    main()