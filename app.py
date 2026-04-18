from abc import ABC, abstractmethod

class Book(ABC):
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self._available = True   # protected variable

    @abstractmethod
    def get_type(self):
        pass

    def is_available(self):
        return self._available

    def issue(self):
        if self._available:
            self._available = False
            return True
        return False

    def return_book(self):
        self._available = True


class FictionBook(Book):
    def get_type(self):
        return "Fiction"


class NonFictionBook(Book):
    def get_type(self):
        return "Non-Fiction"
    
class Library:
    def __init__(self):
        self.__books = []  

    def add_book(self, book):
        self.__books.append(book)
        print("Book added successfully")

    def show_books(self):
        if not self.__books:
            print("No books available")
            return

        for i, book in enumerate(self.__books):
            status = "Available" if book.is_available() else "Issued"
            print(f"{i+1}. {book.title} by {book.author} ({book.get_type()}) - {status}")

    def issue_book(self, index):
        if index < 0 or index >= len(self.__books):
            print("Invalid book number")
            return

        if self.__books[index].issue():
            print("Book issued successfully")
        else:
            print("Book already issued")

    def return_book(self, index):
        if index < 0 or index >= len(self.__books):
            print("Invalid book number")
            return

        self.__books[index].return_book()
        print("Book returned successfully")

def main():
    lib = Library()

    while True:
        print("\n===== LIBRARY MENU =====")
        print("1. Add Book")
        print("2. Show Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Enter title: ")
            author = input("Enter author: ")
            btype = input("Type (1-Fiction, 2-NonFiction): ")

            if btype == "1":
                book = FictionBook(title, author)
            else:
                book = NonFictionBook(title, author)

            lib.add_book(book)

        elif choice == "2":
            lib.show_books()

        elif choice == "3":
            lib.show_books()
            num = int(input("Enter book number to issue: ")) - 1
            lib.issue_book(num)

        elif choice == "4":
            lib.show_books()
            num = int(input("Enter book number to return: ")) - 1
            lib.return_book(num)

        elif choice == "5":
            print("Thank you!")
            break

        else:
            print("Invalid choice")


# Run program
main()