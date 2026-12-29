import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="library_db",
)
cursor = conn.cursor()


def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    cursor.execute(
        "INSERT INTO books (title, author) VALUES (%s, %s)",
        (title, author),
    )
    conn.commit()
    print("Book added successfully!\n")


def view_books():
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()
    print("\n--- Library Books ---")
    for row in rows:
        print(f"ID: {row[0]} | Title: {row[1]} | Author: {row[2]} | Status: {row[3]}")
    print()


def update_status():
    book_id = input("Enter Book ID to update: ")
    new_status = input("Enter new status (Available/Issued): ")
    cursor.execute(
        "UPDATE books SET status = %s WHERE id = %s",
        (new_status, book_id),
    )
    conn.commit()
    print("Status updated!\n")


def delete_book():
    book_id = input("Enter Book ID to delete: ")
    cursor.execute("DELETE FROM books WHERE id = %s", (book_id,))
    conn.commit()
    print("Book deleted!\n")


while True:
    print("1. Add Book  2. View Books  3. Update Status  4. Delete Book  5. Exit")
    choice = input("Choose an option: ")
    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        update_status()
    elif choice == "4":
        delete_book()
    elif choice == "5":
        break
    else:
        print("Invalid choice.\n")

cursor.close()
conn.close()