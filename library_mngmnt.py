# Mostapha: MODEL CLASSES (Book, Member, Library)

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json


class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self._available = True

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Invalid title")
        self._title = value.strip()

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Invalid author")
        self._author = value.strip()

    @property
    def isbn(self):
        return self._isbn

    @isbn.setter
    def isbn(self, value):
        if not value:
            raise ValueError("Invalid ISBN")
        self._isbn = value

    @property
    def available(self):
        return self._available

    def borrow(self):
        if not self._available:
            raise Exception("Book is not available")
        self._available = False

    def return_book(self):
        self._available = True

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "available": self.available
        }


class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self._borrowed_books = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Invalid name")
        self._name = value.strip()

    @property
    def member_id(self):
        return self._member_id

    @member_id.setter
    def member_id(self, value):
        if not value:
            raise ValueError("Invalid ID")
        self._member_id = value

    @property
    def borrowed_books(self):
        return self._borrowed_books.copy()

    def borrow_book(self, book):
        if not book.available:
            raise Exception("Book not available")
        book.borrow()
        self._borrowed_books.append(book)

    def return_book(self, book):
        if book not in self._borrowed_books:
            raise Exception("Book not borrowed by this member")
        book.return_book()
        self._borrowed_books.remove(book)

    def to_dict(self):
        return {
            "name": self.name,
            "member_id": self.member_id,
            "borrowed_count": len(self._borrowed_books)
        }


class Library:
    def __init__(self, name):
        self.name = name
        self._books = {}
        self._members = {}

    def add_book(self, book):
        if book.isbn in self._books:
            raise Exception("Book with this ISBN already exists")
        self._books[book.isbn] = book

    def remove_book(self, isbn):
        if isbn not in self._books:
            raise Exception("Book not found")
        del self._books[isbn]

    def add_member(self, member):
        if member.member_id in self._members:
            raise Exception("Member with this ID already exists")
        self._members[member.member_id] = member

    def remove_member(self, member_id):
        if member_id not in self._members:
            raise Exception("Member not found")
        del self._members[member_id]

    def get_book(self, isbn):
        return self._books.get(isbn)

    def get_member(self, member_id):
        return self._members.get(member_id)

    def borrow_book(self, member_id, isbn):
        member = self._members.get(member_id)
        book = self._books.get(isbn)
        if not member:
            raise Exception("Member not found")
        if not book:
            raise Exception("Book not found")
        member.borrow_book(book)

    def return_book(self, member_id, isbn):
        member = self._members.get(member_id)
        book = self._books.get(isbn)
        if not member:
            raise Exception("Member not found")
        if not book:
            raise Exception("Book not found")
        member.return_book(book)

    def get_all_books(self):
        return list(self._books.values())

    def get_all_members(self):
        return list(self._members.values())

    def search_books(self, keyword):
        keyword = keyword.lower()
        return [book for book in self._books.values()
                if keyword in book.title.lower() or keyword in book.author.lower()]

