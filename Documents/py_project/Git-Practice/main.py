from books import load_books, save_books, show_books


def add_book(books):
    name = input("Enter book name: ")
    print("Welcome to Personal Book Manager - Collaborator Edition!")
    print("Choose priority:")
    print("1. High")
    print("2. Medium")
    print("3. Low")

    priority_choice = input("Enter choice: ")

    priorities = {
        "1": "high",
        "2": "medium",
        "3": "low"
    }

    priority = priorities.get(priority_choice)

    if priority is None:
        print("Invalid priority!")
        return

    book = {
        "name": name,
        "priority": priority
    }

    books.append(book)
    save_books(books)

    print("Book added successfully!")


def show_book_count(books):
    print(f"\nTotal number of books: {len(books)}")


def main():
    books = load_books()

    while True:
        print("\n===== Personal Book Manager =====")
        print("1. Add Book")
        print("2. Show Books")
        print("3. Show Book Count")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_book(books)

        elif choice == "2":
            show_books(books)
            show_book_count(books)

        elif choice == "3":
            show_book_count(books)

        elif choice == "4":
            save_books(books)
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()