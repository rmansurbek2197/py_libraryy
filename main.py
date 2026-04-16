from datetime import datetime, timedelta


class Book:
    def __init__(self, title):
        self.title = title


class Library:
    def __init__(self):
        self.books = []
        self.users = {}

    def add_book(self, book):
        self.books.append(book)

    def add_user(self, name):
        self.users[name] = []

    def borrow(self, user, book_title):
        due = datetime.now() + timedelta(days=7)
        self.users[user].append({"book": book_title, "due": due})

    def fine(self, user):
        now = datetime.now()
        fine = 0
        for b in self.users[user]:
            if now > b["due"]:
                fine += 5
        return fine
