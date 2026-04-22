# Global list to store books
books = []

def add_books():
    n = int(input("How many books to add: "))
    for i in range(n):
        name = input("Enter book name: ")
        books.append({"name": name, "issued": False})
    print("Books added successfully!\n")


def show_books():
    if not books:
        print("No books available.\n")
        return
    
    print("\nAvailable Books:")
    for i, book in enumerate(books):
        status = "Issued" if book["issued"] else "Available"
        print(f"{i+1}. {book['name']} - {status}")
    print()


def issue_books():
    show_books()
    index = int(input("Enter book number to issue: ")) - 1
    
    if 0 <= index < len(books):
        if not books[index]["issued"]:
            books[index]["issued"] = True
            print("Book issued successfully!\n")
        else:
            print("Book already issued.\n")
    else:
        print("Invalid choice.\n")


def return_books():
    show_books()
    index = int(input("Enter book number to return: ")) - 1
    
    if 0 <= index < len(books):
        if books[index]["issued"]:
            books[index]["issued"] = False
            print("Book returned successfully!\n")
        else:
            print("This book was not issued.\n")
    else:
        print("Invalid choice.\n")


# MAIN BODY
def library():
    while True:
        print("1. Add Books")
        print("2. Show Books")
        print("3. Issue Books")
        print("4. Return Books")
        print("5. Exit")
        
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_books()
        elif choice == 2:
            show_books()
        elif choice == 3:
            issue_books()
        elif choice == 4:
            return_books()
        elif choice == 5:
            print("Exit")
            break
        else:
            print("Invalid choice!\n")


# Run program
library()