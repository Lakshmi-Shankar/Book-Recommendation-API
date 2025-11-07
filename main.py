from fastapi import FastAPI, HTTPException
import json

# Initialize the FastAPI app
app = FastAPI(title="Book Recommendation API")

# Load books from the JSON file
try:
    with open("books.json", "r") as file:
        books = json.load(file)
        print("Books loaded successfully!")
except:
    # If file doesn't exist, create an empty list
    books = []
    print("No books file found, starting with empty list")

# Root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to the Book Recommendation API"}

# Get all books
@app.get("/books")
def get_all_books():
    print("Getting all books...")
    return books

# Get books by genre
@app.get("/books/{genre}")
def get_books_by_genre(genre: str):
    print(f"Searching for books in genre: {genre}")
    
    # Create empty list for filtered books
    filtered_books = []
    
    # Loop through all books
    for book in books:
        # Check if genre matches (case insensitive)
        if book["genre"].lower() == genre.lower():
            filtered_books.append(book)
    
    # If no books found, return 404
    if len(filtered_books) == 0:
        raise HTTPException(status_code=404, detail="No books found for this genre")
    
    return filtered_books

# Add a new book
@app.post("/books")
def add_book(new_book: dict):
    print(f"Adding new book: {new_book}")
    
    # Add the book to our list
    books.append(new_book)
    
    # Save to file
    try:
        with open("books.json", "w") as file:
            json.dump(books, file, indent=4)
        print("Book saved to file!")
    except:
        print("Error saving to file!")
    
    return {"message": "Book added successfully", "book": new_book}

# Delete a book by title
@app.delete("/books/{title}")
def delete_book(title: str):
    print(f"Trying to delete book with title: {title}")
    
    # Flag to check if we found the book
    found = False
    
    # Create new list without the book to delete
    new_books_list = []
    
    # Go through all books
    for book in books:
        # If title doesn't match, keep the book
        if book["title"].lower() != title.lower():
            new_books_list.append(book)
        else:
            # We found the book to delete
            found = True
    
    # If we didn't find the book, return 404
    if not found:
        raise HTTPException(status_code=404, detail="Book not found")
    
    # Update the books list
    books = new_books_list
    
    # Save to file
    try:
        with open("books.json", "w") as file:
            json.dump(books, file, indent=4)
        print("Updated books saved to file!")
    except:
        print("Error saving to file!")
    
    return {"message": f"{title} deleted successfully"}