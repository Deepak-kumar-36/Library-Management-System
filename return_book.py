from utils import issued_book, books

def return_book():
    book_name = input("Enter the book to return: ").strip().upper()
    if book_name in issued_book:
        issued_book.remove(book_name)
        books.append(book_name)
        print("The Book: \"{book_name}\" has been returned.")

    else:
        print("Book has not been issued earlier.")
