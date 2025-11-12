from books import borrow_book

def test_borrow_available_book():
    available_books = ["Jack and Gill", "black sheep", "Napolean",]
    message = borrow_book("black sheep", available_books)
    assert message == "You have borrowed 'black sheep'."
    assert available_books == ["Jack and Gill", "Napolean"]

def test_borrow_unavailable_book():
    available_books = ["Jack and Gill", "Napolean"]
    message = borrow_book("The Hobbit", available_books)
    assert message == "Sorry, 'The Hobbit' is not available."
    assert available_books == ["Jack and Gill", "Napolean"]

def test_empty_list():
    available_books = []
    message = borrow_book("black sheep", available_books)
    assert message == "Sorry, 'black sheep' is not available."
    assert available_books == []

def test_book_list_updates():
    available_books = ["black sheep"]
    borrow_book("black sheep", available_books)
    assert available_books == []


