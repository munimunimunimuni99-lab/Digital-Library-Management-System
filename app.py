from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/add_book', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        category = request.form['category']

        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO books (title, author, category) VALUES (?, ?, ?)",
            (title, author, category)
        )

        conn.commit()
        conn.close()

        return "Book Added Successfully!"

    return render_template('add_book.html')

@app.route('/view_books')
def view_books():
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    conn.close()

    return render_template(
        'view_books.html',
        books=books
    )
@app.route('/search_book', methods=['GET', 'POST'])
def search_book():
    if request.method == 'POST':
        title = request.form['title']

        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM books WHERE title LIKE ?",
            ('%' + title + '%',)
        )

        books = cursor.fetchall()
        conn.close()

        return render_template(
            'view_books.html',
            books=books
        )

    return render_template('search_book.html')

@app.route('/delete_book/<int:id>')
def delete_book(id):
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM books WHERE id = ?", (id,)
    )

    conn.commit()
    conn.close()

    return "Book Deleted Successfully!"

@app.route('/edit_book/<int:id>', methods=['GET', 'POST'])
def edit_book(id):
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        category = request.form['category']

        cursor.execute(
            "UPDATE books SET title=?, author=?, category=? WHERE id=?",
            (title, author, category, id)
        )

        conn.commit()
        conn.close()

        return "Book Updated Successfully!"

    cursor.execute("SELECT * FROM books WHERE id=?", (id,))
    book = cursor.fetchone()

    conn.close()

    return render_template('edit_book.html', book=book)

if __name__ == '__main__':
    app.run(debug=True)
