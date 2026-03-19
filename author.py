class Author:
	def __init__(self, name, nationality):
		"""Initializes the Author with a name and nationality."""
		self.name = name
		self.nationality = nationality

	def __str__(self):
		"""Returns a string representation of the Author object."""
		return f"{self.name}, {self.nationality}"

	def describe(self):
		"""Prints the full description of the Author."""
		print(f"Author Name: {self.name}")
		print(f"Nationality: {self.nationality}")