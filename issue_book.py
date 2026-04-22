from utils import books, issued_book, requested_book

def issue_book():
    book_name = input("Enter the book to issue: ").strip().upper()
    if book_name in books:
        books.remove(book_name)
        issued_book.append(book_name)
        print(f"Book: \"{book_name}\" has been issued.")

    else:
        
        print("Book is not available.")
        requested_book.append(book_name)
