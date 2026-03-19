# Assuming that the Author class is already defined in another file (author.py) and imported from author import Author
import time
from datetime import datetime, timedelta
from author import Author

class Book:
	"""Represents a book with title, author, genre, and availability status."""

	def __init__(self, title: str, author: Author, genre: str, available: bool = True):
		"""
		Initializes a book with its title, author, genre, and availability.
		"""
		self.title = title
		self.author = author # This will be an instance of the Author class
		self.genre = genre
		self.available = available
		self.borrowed_time = None # To store the datetime when the book is borrowed

	def borrow(self):
		"""Marks the book as borrowed and records the borrowing date and time."""
		if self.available:
			self.available = False
			self.borrowed_time = datetime.now() # Store the timestamp when borrowed
			print(f"'{self.title}' has been borrowed on {self.borrowed_time.strftime('%Y-%m-%d %H:%M:%S')}.")
		else:
			print(f"Sorry, '{self.title}' is already borrowed.")

	def return_book(self):
		"""Marks the book as returned and calculates borrow duration."""
		if not self.available:
			return_time = datetime.now() + timedelta(days=7)
			duration = return_time - self.borrowed_time
			print(f"'{self.title}' returned on {return_time.strftime('%Y-%m-%d %H:%M:%S')}.")
			print(f"Borrowed for {duration.days} days and {duration.seconds // 3600} hours.")
			self.available = True
			self.borrowed_time = None
		else:
			print(f"'{self.title}' was not borrowed.")

	def __str__(self):
		"""Returns a string representation of the book."""
		return f"{self.title} by {self.author.name} ({'Available' if self.available else 'Borrowed'})"