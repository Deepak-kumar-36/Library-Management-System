from add_book import add_book
from show_book import show_book
from issue_book import issue_book
from return_book import return_book
from 


def People():
    print("\n 1. Reader")
    print("\n 2. Librarian")
    
    choice = int(input("Enter your choice:"))

    if choice == 1:
        reader()
    
    elif choice == 2:
        librarian()

    else:
        print("Invalid Choice.")

def library():
    while True:
        print("\n 1. Add Book")
        print("\n 2. Show Book")
        print("\n 3. Issue Book")
        print("\n 4. Return Book")
        print("\n 5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_book()

        elif choice == 2:
            show_book()

        elif choice == 3:
            issue_book()

        elif choice == 4:
            return_book()

        elif choice == 5:
            print("Thank You.")
            break

        else:
            print("Invalid Choice.")


library()
