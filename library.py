import json
from book import Book
from member import Member

class Library:
    def __init__(self):
        self.books = []
        self.members = []
        self.load_data()

    def add_book(self, title, author, isbn):
        b = Book(title, author, isbn)
        self.books.append(b)
        self.save_data()

    def register_member(self, name, member_id):
        m = Member(name, member_id)
        self.members.append(m)
        self.save_data()

    def find_book(self, isbn):
        for b in self.books:
            if b.isbn == isbn:
                return b
        return None

    def find_member(self, member_id):
        for m in self.members:
            if m.member_id == member_id:
                return m
        return None

    def lend_book(self, member_id, isbn):
        m = self.find_member(member_id)
        b = self.find_book(isbn)
        if m and b and b.available:
            m.borrow_book(b)
            self.save_data()
            return True
        return False

    def take_return(self, member_id, isbn):
        m = self.find_member(member_id)
        b = self.find_book(isbn)
        if m and b:
            if m.return_book(b):
                self.save_data()
                return True
        return False

    def analytics(self):
        total_borrowed = sum(1 for b in self.books if not b.available)
        total_members = len(self.members)
        return total_borrowed, total_members

    def save_data(self):
        data = {
            "books": [
                {"title": b.title, "author": b.author, "isbn": b.isbn, "available": b.available}
                for b in self.books
            ],
            "members": [
                {"name": m.name, "member_id": m.member_id, "borrowed_books": m.borrowed_books}
                for m in self.members
            ]
        }
        with open("library.json", "w") as f:
            json.dump(data, f)

    def load_data(self):
        try:
            with open("library.json", "r") as f:
                data = json.load(f)
                self.books = [Book(d["title"], d["author"], d["isbn"], d["available"]) for d in data["books"]]
                self.members = []
                for m in data["members"]:
                    mem = Member(m["name"], m["member_id"])
                    mem.borrowed_books = m["borrowed_books"]
                    for isbn in mem.borrowed_books:
                        book = self.find_book(isbn)
                        if book:
                            book.available = False
                    self.members.append(mem)
        except:
            self.books = []
            self.members = []
