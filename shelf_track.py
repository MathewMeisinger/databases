"""
CAPSTONE PROJECT DATABASES
TASK 31
shelf_track task

"""
# Import the SQLite module used for database creation and queries.
import sqlite3


def book_details(cursor, db):
    """
    Display the title, author name, and country for all stored books.

    The function reads all book records and all author records, matches them
    using the stored author ID, and prints the combined results in a readable
    format.
    """

    # Retrieve all book rows from the database.
    cursor.execute(
        '''
        SELECT * FROM book 
        '''
    )
    books = cursor.fetchall()

    # Retrieve all author rows from the database.
    cursor.execute(
        '''
        SELECT * FROM author
        '''
    )
    authors = cursor.fetchall()

    print('\n\t\tDetails')
    print('\t\t-------------------------------------------------------------')
    # Match each book to its author by comparing the author IDs.
    for book in books:
        # Use the book's author ID to find the related author record.
        link_value = book[2]
        for author in authors:
            if author[0] == link_value:
                print(f'''
                    Title:\t\t\t {book[1]}
                    Author's Name:\t\t {author[1]}
                    Author's Country:\t\t {author[2]}
                    -----------------------------------------------------------------
                    ''')
                break


def enter_book(cursor, db):
    """
    Add a new book and author record to the database.

    The function collects the required values from the user, validates the
    numeric fields, then inserts the book into the `book` table and the author
    into the `author` table.
    """

    # Repeatedly prompt until the required values are entered correctly.
    while True:
        title = input("Enter book title: ")
        author = input("Author's name: ")
        author_country = input("Author's country: ")
        user_id = input("Enter book ID: ")
        user_authorID = input("Enter author ID: ")
        user_qty = input("Enter quantity of books available: ")

        # Validate the numeric inputs before converting them to integers.
        if (user_id.isnumeric() and len(user_id) == 4 and
            user_authorID.isnumeric() and len(user_authorID) == 4 and
            user_qty.isnumeric() and len(user_qty) > 0):
            id = int(user_id)
            authorID = int(user_authorID)
            qty = int(user_qty)

            # Insert the new book record.
            cursor.execute(
                '''
                INSERT INTO book (id, title, authorID, qty)
                VALUES (?, ?, ?, ?)
                ''', (id, title, authorID, qty)
            )
            db.commit()

            # Insert the corresponding author record.
            cursor.execute(
                '''
                INSERT INTO author (id, name, country)
                VALUES (?, ?, ?)
                ''', (authorID, author, author_country)
            )
            db.commit()
            print(f"\nBook '{title}' added successfully!\n")
            return
        elif not user_id.isnumeric() or len(user_id) != 4:
            # Book IDs must be numeric and four digits long.
            print(
                '\nBook ID is required to be numeric and 4 digits long, '
                'please try again.'
            )
        elif not user_authorID.isnumeric() or len(user_authorID) != 4:
            # Author IDs must be numeric and four digits long.
            print(
                '\nAuthor ID is required to be numeric and 4 digits long, '
                'please try again.'
            )
        elif not user_qty.isnumeric() or len(user_qty) <= 0:
            # Quantity must be a positive number.
            print('\nQuantity required to be bigger than 0, please try again.')
        else:
            print('\nProvided inputs not in required format, please try again')


def update_book(cursor, db):
    """
    Update an existing book or its related author details.

    The function asks for a book ID, displays the selected record, and then
    allows the user to update the quantity, the author's name, the author's
    country, or both author fields before returning to the main menu.
    """

    # Prompt for a valid four-digit book ID.
    while True:
        user_input = input("\nEnter the book ID you wish to update: ")
        if user_input.isnumeric() and len(user_input) == 4:
            id = int(user_input)

            # Retrieve the selected book and its author details with a join.
            cursor.execute(
                '''
                SELECT 
                    author.name,
                    author.country,
                    book.title,
                    book.qty
                FROM
                    author
                INNER JOIN
                    book
                ON
                    book.authorID = author.id
                WHERE
                    book.id = ?;
                ''', (id,)
            )
            author_details = cursor.fetchone()

            # Display the current details of the selected book.
            print('\n\t Selected Book: ')
            print(f'''
                    Title:\t {author_details[2]}
                    Author:\t {author_details[0]}
                    Country:\t {author_details[1]}
                    Quantity:\t {author_details[3]}
                    ''')
            
            # Offer the available update options for the selected record.
            while True:
                choice = input('''
                    What do you want to do with this book?
                    1. Change the quantity of the book
                    2. Update author's name
                    3. Update author's country
                    4. Update both name and country of the author
                    5. Return to main menu
                    ''')
                
                # Update the stored quantity only.
                if choice == '1':
                    user_input = input('\nWhat is the updated quantity of books? ')

                    # Ensure the new quantity is a positive integer.
                    try:
                        quantity = int(user_input)

                        if quantity > 0:
                            cursor.execute(
                                '''
                                UPDATE book
                                SET qty = ?
                                WHERE id = ?
                                ''', (quantity, id)
                            )
                            db.commit()
                            print('\nBook Quantity update successfully')
                        else:
                            print('\nCannot enter a value smaller than 0, try again')
                    except ValueError:
                        print('\nInvalid input, try again')

                # Update the author's name only.
                elif choice == '2':
                    # Collect the replacement author name.
                    new_name = input("\nWhat is the author's new name? ")

                    # Update the author name linked to the selected book.
                    cursor.execute(
                        '''
                        UPDATE author
                        SET name = ?
                        WHERE id = (
                            SELECT authorID
                            FROM book 
                            WHERE id = ?
                        )
                        ''', (new_name, id,)
                    )
                    # Save the change and inform the user.
                    db.commit()
                    print('\n Author name updated successfully')
                
                # Update the author's country only.
                elif choice == '3':
                    # Collect the replacement country value.
                    new_country = input("\nWhat is the author's new country? ")

                    # Update the country linked to the selected book.
                    cursor.execute(
                        '''
                        UPDATE author
                        SET country = ?
                        WHERE id = (
                            SELECT authorID
                            FROM book 
                            WHERE id = ?
                        )
                        ''', (new_country, id,)
                    )
                    # Save the change and inform the user.
                    db.commit()
                    print('\n Author country updated successfully')
                
                # Update both the author's name and country.
                elif choice == '4':
                    # Collect both replacement values.
                    new_name = input("\nWhat is the author's new name? ")
                    new_country = input("\nWhat is the author's new country? ")

                    # Update the country first.
                    cursor.execute(
                        '''
                        UPDATE author
                        SET country = ?
                        WHERE id = (
                            SELECT authorID
                            FROM book 
                            WHERE id = ?
                        )
                        ''', (new_country, id,)
                    )
                    # Save the country change.
                    db.commit()

                    # Update the author name.
                    cursor.execute(
                        '''
                        UPDATE author
                        SET name = ?
                        WHERE id = (
                            SELECT authorID
                            FROM book 
                            WHERE id = ?
                        )
                        ''', (new_name, id,)
                    )
                    # Save the name change and inform the user.
                    db.commit()

                    print('\n Author name and country updated successfully')

                # Return to the main menu without making further changes.
                elif choice == '5':
                    return
                else:
                    print('\nInvalid choice, try again.')
                   
        else:
            print('\nInvalid book ID, please try again')
        

def delete_book(cursor, db):
    """
    Delete a book record from the database.

    The function asks for a book ID, displays the selected book for
    confirmation, and then removes it from the `book` table if the user
    confirms the deletion.
    """

    # Continue prompting until a valid book ID is supplied.
    while True:
        user_input = input("\nEnter the ID for the book you wish to delete: ")
        
        # Validate the book ID format before querying the database.
        if user_input.isnumeric() == True and len(user_input) == 4:
            delete_id = int(user_input)

            # Retrieve the selected book so the user can confirm deletion.
            cursor.execute(
                '''
                SELECT * FROM book
                WHERE id = ?
                ''', (delete_id,)
            )
            temp_book = cursor.fetchone()

            if temp_book:
                print(f'''\n
                    Chosen book:
                    Title:      {temp_book[1]}
                    ID:         {temp_book[0]}
                    Quantity:   {temp_book[3]}
                    ''')
                
                user_choice = input('\nConfirm this is this the book you want to delete (y/n): ')

                if user_choice.lower() == 'y':
                    # Delete the selected book and commit the change.
                    cursor.execute(
                    """
                    DELETE FROM book
                    WHERE id = ?
                    """, (delete_id,)
                    )
                    db.commit()

                    # Inform the user of the deletion and return to the menu.
                    print(f"\nBook with ID: {delete_id} deleted successfully.\n")
                    break
                elif user_choice.lower() == 'n':
                    break
                else:
                    print('Invalid choice')
        else:
            print('\nBook ID provided not valid, please try again')



def search_books(cursor, db):
    """
    Search for books in the database using different lookup options.

    The user can search by book ID, title, or author ID. Matching records are
    then displayed in a readable format.
    """

    # Ask how the user wants to search the stored book records.
    while True:
        choice = input(
            """
            How would you like to search the database:
            1. Book ID
            2. Title of book
            3. Author ID
            4. Return to Main Menu
            """
        )

        # Search by book ID.
        if choice == '1':
            user_choice = input('\nEnter the ID of the book you are searching for: ')

            # Book IDs must be four-digit numeric values.
            if user_choice.isdigit() == True and len(user_choice) == 4:
                choice_id = int(user_choice)

                # Query the database for the matching book record.
                cursor.execute(
                    """
                    SELECT * FROM book
                    WHERE id = ?
                    """, (choice_id,)
                )

                # Only one result is expected because book IDs are unique.
                result = cursor.fetchone()

                if result:
                    print(
                    f"""
                    ID:\t\t {result[0]}
                    Title:\t {result[1]}
                    AuthorID:\t {result[2]}
                    """
                    )
                else:
                    print(f'\nNo book with ID {choice_id} found.')
            else:
                print('\nInvalid book ID, please try again')

        # Search by book title using a wildcard pattern.
        elif choice == '2':
            temp_title = input("Enter the Title of the book you are searching for: ")
            choice_title = '%' + temp_title + '%'
            
            # Query the database for titles that contain the search text.
            cursor.execute(
                """
                SELECT * FROM book
                WHERE title LIKE ?
                """, (choice_title,)
            )

            # Multiple matching titles may be returned.
            result = cursor.fetchall()

            if len(result) == 0:
                print('\nNo books with that title found, try again')
            else:
                # Print every matching record.
                for row in result:
                    print(
                        f"""
                        ID:\t\t {row[0]}
                        Title:\t {row[1]}
                        AuthorID:\t {row[2]}
                        """
                    )

        # Search by author ID.
        elif choice == '3':
            user_choice = input("Enter the Author ID of the book you are looking for: ")
            
            if user_choice.isnumeric() == True and len(user_choice) == 4:
                choice_authorID = int(user_choice)

                # Query the database for books linked to the selected author.
                cursor.execute(
                    """
                    SELECT * FROM book
                    WHERE authorID = ?
                    """, (choice_authorID,)
                )

                # Multiple books may share the same author ID.
                result = cursor.fetchall()

                # Print all matching records for the author.
                if len(result) == 0:
                    print('\nNo books found for the given author ID, please try again')
                else:
                    for row in result:
                        print(
                            f"""
                            ID:\t\t {row[0]}
                            Title:\t\t {row[1]}
                            AuthorID:\t {row[2]}
                            """
                        )
            else:
                print('Invalid input, try again')

        # Return to the main menu.
        elif choice == '4':
            return
        else:
            print("Invalid choice, try again")


def main():
    """
    Run the main menu for the ebook store manager.

    This function opens the database connection, creates the required tables if
    needed, inserts starter data when the tables are empty, and routes the user
    to the selected menu option.
    """

    # Open the database connection and handle connection errors.
    try:
        # Connect to the SQLite database file.
        db = sqlite3.connect('ebookstore.db')

        # Create a cursor for executing SQL statements.
        cursor = db.cursor()

        # Create the `book` table if it does not already exist.
        cursor.execute(
            '''
            CREATE TABLE IF NOT EXISTS book (
                id INTEGER PRIMARY KEY,
                title TEXT,
                authorID INTEGER,
                qty INTEGER
            )
            '''
        )

        # Save the table creation statement.
        db.commit()

        # Create the `author` table if it does not already exist.
        cursor.execute(
            '''
            CREATE TABLE IF NOT EXISTS author (
            id INTEGER PRIMARY KEY,
            name TEXT,
            country TEXT
            )
            '''
        )

        # Save the table creation statement.
        db.commit()

        # Check whether the author table needs starter data.
        cursor.execute('SELECT COUNT(*) FROM author')
        author_count = cursor.fetchone()[0]

        # Seed the author table only if it is empty.
        if author_count == 0:
            initial_authors = [
                (1290, 'Charles Dickens', 'England'),
                (8937, 'J.K. Rowling', 'England'),
                (2356, 'C.S. Lewis', 'Ireland'),
                (6380, 'J.R.R. Tolkien', 'South Africa'),
                (5620, 'Lewis Carroll', 'England')
            ]

            cursor.executemany(
                '''
                INSERT INTO author (id, name, country)
                VALUES (?, ?, ?)
                ''', initial_authors
            )
            db.commit()

        # Check whether the book table needs starter data.
        cursor.execute("SELECT COUNT(*) FROM book")
        count = cursor.fetchone()[0]

        # Seed the book table only if it is empty.
        if count == 0:
            initial_books = [
                (3001, 'A Tale of Two Cities', 1290, 30),
                (3002, 'Harry Potter and the Philosopher\'s Stone', 8937, 40),
                (3003, 'The Lion, the Witch and the Wardrobe', 2356, 25),
                (3004, 'The Lord of the Rings', 6380, 37),
                (3005, 'Alice\'s Adventures in Wonderland', 5620, 12)
            ]
            cursor.executemany(
                '''
                INSERT INTO book (id, title, authorID, qty)
                VALUES (?, ?, ?, ?)
                ''', initial_books
            )
            db.commit()

        # Repeatedly display the main menu until the user exits.
        while True:
            menu = input(
                '''
                Select an option: 
                1. Enter a new book
                2. Update an existing book
                3. Delete an existing book
                4. Search existing books
                5. View details of all books
                0. Exit
                '''
            )

            if menu == '1':
                enter_book(cursor, db)
            elif menu == '2':
                update_book(cursor, db)
            elif menu == '3':
                delete_book(cursor, db)
            elif menu == '4':
                search_books(cursor, db)
            elif menu == '5':
                book_details(cursor, db)
            elif menu == '0':
                print("\nExiting program...")
                break
            else:
                print("\nInvalid option. Please try again.")

    except Exception as e:
        print(f"An error occurred while connecting to the database: {e}")
        db.rollback()
    finally:
        # Always close the database connection before exiting.
        db.close()


if __name__ == "__main__":
    main()