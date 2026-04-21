# Ebook Store Database Manager

## Overview

This project is a command-line SQLite database application written in Python. It allows a user to manage a small ebook store database by adding books, updating stored book and author details, deleting books, searching for books, and viewing all book information.

The program demonstrates the use of Python functions, user input handling, SQLite database operations, SQL queries, and menu-driven program flow.

## Features

- Create and connect to a local SQLite database
- Create `book` and `author` tables if they do not already exist
- Seed the database with starter book and author data when empty
- Enter a new book
- Update book quantity or related author details
- Delete an existing book
- Search for books by:
  - book ID
  - title
  - author ID
- View the details of all books and their authors

## Project Files

- `shelf_track.py` — main Python application
- `ebookstore.db` — SQLite database file used by the program

## Requirements

- Python 3.x

No third-party packages are required. The project uses Python’s built-in `sqlite3` module.

## How to Run

1. Open a terminal.
2. Navigate to this project folder.
3. Run the script with:

```bash
python shelf_track.py
```

## How the Program Works

When the script starts, it connects to `ebookstore.db` and ensures the required tables exist.

If the database tables are empty, the script inserts starter records for books and authors.

The program then displays a menu with the following options:

1. Enter a new book
2. Update an existing book
3. Delete an existing book
4. Search existing books
5. View details of all books
0. Exit

## Database Notes

The application works with two related tables:

- `book` — stores the book ID, title, author ID, and quantity
- `author` — stores the author ID, author name, and country

The `authorID` field in the `book` table is used to match each book to its author.

## Example Usage

```text
Select an option:
1. Enter a new book
2. Update an existing book
3. Delete an existing book
4. Search existing books
5. View details of all books
0. Exit
```

## Notes

- The program was kept unchanged in terms of logic and intended output behavior.
- Comments and documentation were improved for readability and maintainability.
- The database file is part of the project and is used directly by the script.