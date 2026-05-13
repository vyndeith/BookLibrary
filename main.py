
import json
import os

FILE = "books.json"

def load_books():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                return json.load(f)
        except:
            return []
    return []

def save_books(books):
    with open(FILE, "w") as f:
        json.dump(books, f, indent=2)

def add_book(books):
    title = input("title: ").strip()
    if not title:
        print("title cannot be empty")
        return
    author = input("author: ").strip()
    if not author:
        print("author cannot be empty")
        return
    try:
        year = int(input("year: ").strip())
    except ValueError:
        print("invalid year")
        return
    books.append({"title": title, "author": author, "year": year, "status": "available"})
    save_books(books)
    print("book added")

def show_books(books):
    if not books:
        print("no books")
        return
    for i, b in enumerate(books, 1):
        print(f"{i}. {b['title']} - {b['author']} ({b['year']}) [{b['status']}]")

def search_books(books):
    query = input("search (title or author): ").strip().lower()
    results = [b for b in books if query in b["title"].lower() or query in b["author"].lower()]
    if not results:
        print("no results")
    else:
        for b in results:
            print(f"{b['title']} - {b['author']} ({b['year']}) [{b['status']}]")

def remove_book(books):
    show_books(books)
    try:
        n = int(input("book number to remove: "))
        if 1 <= n <= len(books):
            removed = books.pop(n - 1)
            save_books(books)
            print(f"removed: {removed['title']}")
        else:
            print("invalid number")
    except ValueError:
        print("invalid input")

def borrow_book(books):
    show_books(books)
    try:
        n = int(input("book number: "))
        if 1 <= n <= len(books):
            book = books[n - 1]
            if book["status"] == "available":
                book["status"] = "borrowed"
                save_books(books)
                print(f"borrowed: {book['title']}")
            else:
                print("book already borrowed")
        else:
            print("invalid number")
    except ValueError:
        print("invalid input")

def return_book(books):
    show_books(books)
    try:
        n = int(input("book number: "))
        if 1 <= n <= len(books):
            book = books[n - 1]
            if book["status"] == "borrowed":
                book["status"] = "available"
                save_books(books)
                print(f"returned: {book['title']}")
            else:
                print("book is not borrowed")
        else:
            print("invalid number")
    except ValueError:
        print("invalid input")

def menu():
    books = load_books()
    while True:
        print("\n--- library ---")
        print("1. add book")
        print("2. show books")
        print("3. search book")
        print("4. remove book")
        print("5. borrow book")
        print("6. return book")
        print("0. exit")
        choice = input("choice: ").strip()
        if choice == "1":
            add_book(books)
        elif choice == "2":
            show_books(books)
        elif choice == "3":
            search_books(books)
        elif choice == "4":
            remove_book(books)
        elif choice == "5":
            borrow_book(books)
        elif choice == "6":
            return_book(books)
        elif choice == "0":
            break
        else:
            print("invalid choice")

menu()