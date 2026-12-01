# Library Book Tracker

A simple console app that tracks books borrowed by users.

## Features
- Borrow a book (with duplicate prevention)
- Save user data to a file
- Load saved data on startup
- Handles missing files with exception handling

## Files
- `library.py` - the core functions
- `main.py` - runs the app

## How to run
python main.py

## Example
borrow_book("Manar", "Clean Code")
borrow_book("Khaled", "Atomic Habits")
save_data("library.txt")