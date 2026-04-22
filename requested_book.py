from utils import requested_book

def requested_book():
    book_name = input("Enter the book to issue: ").strip().upper()
    if book_name in books:
        books.remove(book_name)
        issued_book.append(book_name)
        print(f"Book: \"{book_name}\" has been issued.")

    else:
        print("Book is not available.")
        
