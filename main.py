from author import Author
from book import Book
from patron  import Patron
from library import Library


if __name__ == "__main__": # Indent everything inside this block
# Create some authors
	author1 = Author("Fyodor Dostoyevsky", "Russian")
	author2 = Author("Franz Kafka", "Czech")

	# Create some books
	book1 = Book("White Nights", author1, "Fiction", True)
	book2 = Book("The Metamorphosis", author2, "Fantasy", True)

	# Create a library
	library = Library()

	# Add books to the library
	library.add_book(book1)
	library.add_book(book2)

	# Create patrons
	patron1 = Patron("Chloe", "chloe@gmail.com")
	patron2 = Patron("John", "john@gmail.com")

	# Register patrons
	library.register_patron(patron1)
	library.register_patron(patron2)

	# Patron 1 borrows a book
	patron1.borrow_book(book1)
	# Patron 2 borrows a book
	patron2.borrow_book(book2)

	# List borrowed books
	library.list_borrowed_books()
	
	# Patron 2 attempts to borrow book1 that is not available
	patron2.borrow_book(book1)

	# Patron returns a book
	patron1.return_book(book1)

	# List borrowed books again
	library.list_borrowed_books()