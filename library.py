class LibrarySystem:
    def __init__(self):
        self.library = {}

    def view_all_books(self):
        if not self.library:
            print("No books in library.")
        else:
            for title, details in self.library.items():
                print(f"Title: {title} | Author: {details['author']} | Copies: {details['copies']}")

    def add_book(self, title, author, copies):
        try:
            if not title.strip() or not author.strip():
                raise ValueError("Book title and author cannot be empty.")
            copies = int(copies)
            if copies < 0:
                raise ValueError("Copies cannot be negative.")
            if title in self.library:
                self.library[title]["copies"] += copies
                print(f"Updated '{title}' copies. Total copies: {self.library[title]['copies']}")
            else:
                self.library[title] = {"author": author, "copies": copies}
                print(f"Added '{title}' by {author} with {copies} copies.")
        except ValueError as e:
            print(f"Error: {e}")

    def borrow_book(self, title):
        if title not in self.library:
            print("Book not found.")
            return
        if self.library[title]["copies"] <= 0:
            print(f"'{title}' is out of stock.")
            return
        self.library[title]["copies"] -= 1
        print(f"Borrowed '{title}'. Remaining copies: {self.library[title]['copies']}")

    def return_book(self, title):
        if title not in self.library:
            print("Book not found.")
            return
        self.library[title]["copies"] += 1
        print(f"Returned '{title}'. Total copies: {self.library[title]['copies']}")

    def remove_book(self, title):
        if title in self.library:
            del self.library[title]
            print(f"Removed '{title}' from library.")
        else:
            print("Book not found.")

def main():
    library = LibrarySystem()
    while True:
        print("\n--- Library Management ---")
        print("1. View All Books")
        print("2. Add New Book")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Remove Book")
        print("6. Exit")
        choice = input("Enter choice (1-6): ")

        if choice == "1":
            library.view_all_books()
        elif choice == "2":
            title = input("Enter book title: ")
            author = input("Enter author name: ")
            copies = input("Enter number of copies: ")
            library.add_book(title, author, copies)
        elif choice == "3":
            title = input("Enter book title to borrow: ")
            library.borrow_book(title)
        elif choice == "4":
            title = input("Enter book title to return: ")
            library.return_book(title)
        elif choice == "5":
            title = input("Enter book title to remove: ")
            library.remove_book(title)
        elif choice == "6":
            print("Exiting program.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
