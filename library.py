from book import Book
from patron import Patron

class Library:
	def __init__(self):
		"""Initializes an empty library with lists for books and patrons."""
		self.books = [] # A list to store all books in the library
		self.patrons = [] # A list to store registered patrons

	def add_book(self, book: Book):
		"""Adds a book to the library."""
		self.books.append(book) # Adds the book to the library's book list
		print(f"Book '{book.title}' added to the library.")

	def register_patron(self,  patron: Patron):
		"""Registers a new patron."""
		self.patrons.append(patron) # Adds the patron to the library's patron list
		print(f"Patron '{patron.name}' registered.")

	def list_books(self):
		"""Lists all books in the library with their availability status."""
		if not self.books:
			print("No books in the library.")
			return
			
		print("Books in the library:")
		for book in self.books:
			status = "Aavailable" if book.available else "Borrowed"
			print(f"- {book.title} by {book.author.name} ({status})")

	def list_borrowed_books(self):
		"""Displays all borrowed books and the patrons who borrowed them."""
		borrowed_books = [book for book in self.books if not book.available]

		if not borrowed_books:
			print("No books are currently borrowed.")
			return

		print("Borrowed books:")
		for patron in self.patrons:
			if patron.borrowed_books:
				borrowed_titles = ", ".join(book.title for book in patron.borrowed_books)
				print(f"- {patron.name} has borrowed: {borrowed_titles}")