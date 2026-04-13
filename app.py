from flask import Flask, jsonify, redirect, render_template, request, url_for
from library import Library

app = Flask(__name__)
library = Library.load()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/books')
def api_books():
    query = request.args.get('q', '').strip()
    if query:
        books = library.search_books(query)
    else:
        books = library.list_books()
    return jsonify([book.to_dict() for book in books])

@app.route('/api/book', methods=['POST'])
def api_add_book():
    data = request.get_json(force=True)
    title = data.get('title', '').strip()
    author = data.get('author', '').strip()
    year = int(data.get('year', 0))
    copies = int(data.get('copies', 1))

    if not title or not author or year <= 0 or copies <= 0:
        return jsonify({'error': 'Invalid book data'}), 400

    book = library.add_book(title, author, year, copies)
    library.save()
    return jsonify(book.to_dict()), 201

@app.route('/api/borrow/<int:book_id>', methods=['POST'])
def api_borrow_book(book_id):
    if library.borrow_book(book_id):
        library.save()
        return jsonify({'status': 'borrowed'})
    return jsonify({'error': 'Book unavailable or not found'}), 400

@app.route('/api/return/<int:book_id>', methods=['POST'])
def api_return_book(book_id):
    if library.return_book(book_id):
        library.save()
        return jsonify({'status': 'returned'})
    return jsonify({'error': 'Book not found or not borrowed'}), 400

@app.route('/api/search')
def api_search():
    query = request.args.get('q', '').strip()
    books = library.search_books(query) if query else library.list_books()
    return jsonify([book.to_dict() for book in books])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
