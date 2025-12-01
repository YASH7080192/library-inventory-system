from library import Library

lib = Library()

print("Welcome to Library Inventory System")

while True:
    print("\n1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. View Library Report")
    print("6. Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        t = input("Title: ")
        a = input("Author: ")
        i = input("ISBN: ")
        lib.add_book(t, a, i)
        print("Book Added")

    elif ch == "2":
        n = input("Name: ")
        mid = input("Member ID: ")
        lib.register_member(n, mid)
        print("Member Registered")

    elif ch == "3":
        mid = input("Member ID: ")
        isbn = input("Book ISBN: ")
        if lib.lend_book(mid, isbn):
            print("Book Borrowed")
        else:
            print("Borrow Failed")

    elif ch == "4":
        mid = input("Member ID: ")
        isbn = input("Book ISBN: ")
        if lib.take_return(mid, isbn):
            print("Book Returned")
        else:
            print("Return Failed")

    elif ch == "5":
        tb, tm = lib.analytics()
        print(f"Total Borrowed Books: {tb}")
        print(f"Total Members: {tm}")

    elif ch == "6":
        break

    else:
        print("Invalid Choice")
