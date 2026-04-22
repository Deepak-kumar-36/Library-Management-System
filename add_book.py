from utils import books

def add_book():
    book_name = input("Enter the book name: ").strip().upper()
    books.append(book_name)
    print(f"Book: \"{book_name}\" Added Successfully.")