# Assuming that the Book class is already defined in another file (book.py)
from book import Book  # Importing the Book class

class Patron:
	"""Represents a library patron with name, email, and borrowed books."""

	def __init__(self, name: str, email: str):
		""" 
		Initializes a patron with a name and email. 
		Also initializes an empty list for borrowed books.
		"""
		self.name = name
		self.email = email
		self.borrowed_books = []  # List to track books borrowed by the patron

	def borrow_book(self, book: Book):
		"""Allows the patron to borrow a book if available."""
		if book.available:
			book.borrow()
			self.borrowed_books.append(book) # Add the book to the patron's list
		else:
			print(f"Sorry, {book.title} is not available.")

	def return_book(self, book: Book):
		"""Allows the patron to return a borrowed book."""
		if book in self.borrowed_books:
			book.return_book()
			self.borrowed_books.remove(book) # Remove the book from the patron's list


	def __str__(self):
		"""Returns a string represantation of the patron."""
		borrowed_titles = ", ".join(book.title for book in self.borrowed_books) or "No books borrowed"
		return f"Patron: {self.name}, Email: {self.email}, Borrowed Books: {borrowed.titles}"