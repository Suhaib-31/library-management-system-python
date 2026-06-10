import os

FILE_NAME = "books.txt"

class Book:
    def __init__(self, title, author, status="Available"):
        self.title = title
        self.author = author
        self.status = status

    def __str__(self):
        return f"{self.title},{self.author},{self.status}"


def load_books():
    books = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                data = line.strip().split(",")

                if len(data) == 3:
                    books.append(Book(data[0], data[1], data[2]))

    return books


def save_books(books):
    with open(FILE_NAME, "w") as file:
        for book in books:
            file.write(str(book) + "\n")


def add_book(books):
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    books.append(Book(title, author))
    save_books(books)

    print("Book Added Successfully!")


def view_books(books):
    if not books:
        print("No books available!")
        return

    print("\nLibrary Books")
    print("-" * 50)

    for book in books:
        print(
            f"Title: {book.title} | "
            f"Author: {book.author} | "
            f"Status: {book.status}"
        )


def issue_book(books):
    title = input("Enter Book Title to Issue: ")

    for book in books:
        if book.title.lower() == title.lower():

            if book.status == "Issued":
                print("Book already issued!")
                return

            book.status = "Issued"
            save_books(books)

            print("Book Issued Successfully!")
            return

    print("Book not found!")


def return_book(books):
    title = input("Enter Book Title to Return: ")

    for book in books:
        if book.title.lower() == title.lower():

            if book.status == "Available":
                print("Book is already available!")
                return

            book.status = "Available"
            save_books(books)

            print("Book Returned Successfully!")
            return

    print("Book not found!")


books = load_books()

while True:

    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_book(books)

    elif choice == "2":
        view_books(books)

    elif choice == "3":
        issue_book(books)

    elif choice == "4":
        return_book(books)

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid Choice!")