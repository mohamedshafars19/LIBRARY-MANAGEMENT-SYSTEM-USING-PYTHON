# ===== LIBRARY MANAGEMENT SYSTEM (RECURSIVE + FUNCTION BASED) =====

books = []

# -------- ADD BOOK --------
def add_book():
    name = input("Enter book name: ").strip()

    if name == "":
        print("Book name cannot be empty!")
        return

    # Check duplicate using recursion
    if search_book(name) != -1:
        print("Book already exists!")
        return

    books.append({"name": name, "available": True})
    print("Book added successfully!")


# -------- VIEW BOOKS (RECURSIVE) --------
def view_books(index=0):
    if not books:
        print("No books available.")
        return

    if index >= len(books):
        return

    book = books[index]
    status = "Available" if book["available"] else "Borrowed"
    print(f"{index+1}. {book['name']} - {status}")

    view_books(index + 1)


# -------- SEARCH BOOK (RECURSIVE) --------
def search_book(name, index=0):
    if index >= len(books):
        return -1

    if books[index]["name"].lower() == name.lower():
        return index

    return search_book(name, index + 1)


# -------- BORROW BOOK --------
def borrow_book():
    name = input("Enter book name to borrow: ").strip()

    index = search_book(name)

    if index == -1:
        print("Book not found!")
        return

    if books[index]["available"]:
        books[index]["available"] = False
        print("Book borrowed successfully!")
    else:
        print("Book already borrowed!")


# -------- RETURN BOOK --------
def return_book():
    name = input("Enter book name to return: ").strip()

    index = search_book(name)

    if index == -1:
        print("Book not found!")
        return

    if not books[index]["available"]:
        books[index]["available"] = True
        print("Book returned successfully!")
    else:
        print("Book was not borrowed!")


# -------- DELETE BOOK --------
def delete_book():
    name = input("Enter book name to delete: ").strip()

    index = search_book(name)

    if index == -1:
        print("Book not found!")
        return

    removed = books.pop(index)
    print(f"Book '{removed['name']}' deleted successfully!")


# -------- COUNT BOOKS (RECURSIVE) --------
def count_books(index=0):
    if index >= len(books):
        return 0
    return 1 + count_books(index + 1)


# -------- MENU (RECURSIVE) --------
def menu():
    print("\n===== LIBRARY MENU =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Delete Book")
    print("6. Count Books")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_book()
        menu()

    elif choice == '2':
        view_books()
        menu()

    elif choice == '3':
        borrow_book()
        menu()

    elif choice == '4':
        return_book()
        menu()

    elif choice == '5':
        delete_book()
        menu()

    elif choice == '6':
        total = count_books()
        print(f"Total books: {total}")
        menu()

    elif choice == '7':
        print("Exiting program...")
        return

    else:
        print("Invalid choice!")
        menu()


# -------- RUN PROGRAM --------
menu()