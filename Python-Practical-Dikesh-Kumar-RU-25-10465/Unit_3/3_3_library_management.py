# Name: Dikesh Kumar | Roll No: RU-25-10465 | Unit: 3 | Question: 3.3
# OOP Library Management System
from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        if not Book.valid_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = []
        self.fine_balance = 0.0

class Library:
    loan_days = 14

    def __init__(self):
        self.books, self.members, self.transactions = [], [], []

    @classmethod
    def set_loan_days(cls, days):
        if days > 0: cls.loan_days = days

    def issue(self, member, book):
        if not book.available: raise ValueError("Book is not available")
        if len(member.borrowed) >= 3: raise ValueError("Borrowing limit reached")
        book.available = False
        due = date.today() + timedelta(days=self.loan_days)
        member.borrowed.append((book, due))
        self.transactions.append(f"{member.name} borrowed {book.title}; due {due}")

    def return_book(self, member, book, return_date=None):
        for item in member.borrowed:
            if item[0] == book:
                due = item[1]
                member.borrowed.remove(item)
                book.available = True
                returned = return_date or date.today()
                late_days = max(0, (returned - due).days)
                fine = late_days * 5
                member.fine_balance += fine
                self.transactions.append(f"{member.name} returned {book.title}; fine Rs.{fine}")
                return fine
        raise ValueError("This member has not borrowed that book")

    def search(self, text):
        return [b for b in self.books if text.lower() in b.title.lower() or text.lower() in b.author.lower()]

library = Library()
library.books = [
    Book("1234567890", "Python Basics", "R. Sharma"),
    Book("1234567890123", "Data Science", "A. Verma"),
    Book("9876543210", "OOP in Python", "S. Khan"),
]
member = Member("M101", "Student")
library.members.append(member)

while True:
    print("\\n1 Search books  2 Issue book  3 Return book  4 Show transactions  0 Exit")
    choice = input("Choice: ").strip()
    try:
        if choice == "0": break
        elif choice == "1":
            query = input("Title/author: ")
            for book in library.search(query):
                print(book.title, "|", book.author, "|", "Available" if book.available else "Issued")
        elif choice in ("2", "3"):
            for i, book in enumerate(library.books, 1): print(i, book.title)
            book = library.books[int(input("Book number: ")) - 1]
            if choice == "2":
                library.issue(member, book)
                print("Book issued.")
            else:
                fine = library.return_book(member, book)
                print("Book returned. Fine: Rs.", fine)
        elif choice == "4":
            print("\\n".join(library.transactions) or "No transactions yet")
        else: print("Invalid choice")
    except (ValueError, IndexError) as error:
        print("Error:", error)
