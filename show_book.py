from utils import books

def show_book():
    if len(books) == 0:
        print("No Books available.")

    else:
        print("List of Books available: ")
        for book in books:
            print(book)