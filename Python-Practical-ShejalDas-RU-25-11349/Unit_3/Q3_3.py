# Name: Shejal Das | Roll No: RU-25-11349 | Unit: 3 | Question: 3.3
# OOP library management system
from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = []
        self.fine = 0

class Library:
    default_loan_days = 14
    def __init__(self):
        self.books, self.members, self.logs = {}, {}, []

    @classmethod
    def set_loan_days(cls, days):
        cls.default_loan_days = days

    def add_book(self, book):
        self.books[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def issue(self, isbn, member_id):
        if isbn not in self.books or member_id not in self.members:
            print("Book or member not found."); return
        book, member = self.books[isbn], self.members[member_id]
        if not book.available or len(member.borrowed) >= 3:
            print("Book unavailable or borrowing limit reached."); return
        book.available = False
        due = date.today() + timedelta(days=self.default_loan_days)
        member.borrowed.append((isbn, due))
        self.logs.append(f"Issued {isbn} to {member.name}; due {due}")

    def return_book(self, isbn, member_id):
        if member_id not in self.members: print("Member not found."); return
        member = self.members[member_id]
        record = next((x for x in member.borrowed if x[0] == isbn), None)
        if not record: print("This member has not borrowed the book."); return
        days_late = max(0, (date.today() - record[1]).days)
        member.fine += days_late * 5
        member.borrowed.remove(record)
        self.books[isbn].available = True
        self.logs.append(f"Returned {isbn}; fine Rs.{days_late * 5}")

    def search(self, term):
        for book in self.books.values():
            if term.lower() in book.title.lower() or term.lower() in book.author.lower():
                print(book.title, "-", book.author, "| Available:", book.available)

library = Library()
library.add_book(Book("1234567890", "Python Basics", "A. Author"))
library.add_book(Book("1234567891", "Data Science", "B. Author"))
library.add_member(Member("M01", "Student"))
while True:
    print("\n1.Search 2.Issue 3.Return 4.Show logs 0.Exit")
    ch = input("Choice: ")
    if ch == "0": break
    elif ch == "1": library.search(input("Title/author: "))
    elif ch == "2": library.issue(input("ISBN: "), input("Member ID: "))
    elif ch == "3": library.return_book(input("ISBN: "), input("Member ID: "))
    elif ch == "4":
        for log in library.logs: print(log)
