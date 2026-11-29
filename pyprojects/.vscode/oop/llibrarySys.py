class Book:
    def __init__(self,title,isbn):
        self.title=title
        self.isbn=isbn
        self.is_available=True

    def __eq__(self, other):
        if  not isinstance(other,Book):
            return False
        return self.isbn==other.isbn


class Member:
    max_books=3
    def __init__(self,name,member_id):
        self.name=name
        self.member_id=member_id
        self.borrowed_books=[]
    def canBorrow(self):
        return len(self.borrowed_books)<self.max_books
    def borrowBook(self,book):
        self.borrowed_books.append(book)        
    def returnBook(self,book):
        self.borrowed_books.remove(book)

class Library:
    def __init__(self):
        self.books=[]
        self.members=[]
    def addBook(self,book):
        self.books.append(book)
    def addMember(self,member):
        self.members.append(member)   

    def _findBook(self,title):
        for item in self.books:
            if item.title==title:
                return item       
        return None              

    def lend(self,member,title):
        book=self._findBook(title) 
        if book is None:
            raise ValueError("book not found")
        if not member.canBorrow():
            raise ValueError("you have exceeded the limit")
        if not book.is_available:
            raise ValueError("sorry book is already taken")
        book.is_available=False
        member.borrowBook(book)
        print(member.name ,"successfully borrowed ",book.title)
    def returnBook(self,member,title):
            book=self._findBook(title)
            if book is None or book not in member.borrowed_books:
                raise ValueError("this member doesnot have that book")
            book.is_available=True
            member.returnBook(book)
            print(member.name," returned ",book.title)

    def available_books(self):
        print("\n ------AVAILABLE BOOKS------")
        for book in self.books:
            if book.is_available:
                print(book.title)
#creating lib
library=Library()
book1=Book("Counting 123","ISBN-111-45-56")
book2=Book("Discrete Math","ISBN-233-54-34")
book3=Book("Random Variables","ISBN-3443-53-23")
book4=Book("Atomic Habits","ISBN-6555-34-56-90")
book5=Book("48 Laws Of Power","ISBN-1111-43-34")
library.addBook(book1)
library.addBook(book2)
library.addBook(book3)
library.addBook(book4)
library.addBook(book5)
#creating members
member1=Member("john","BMW001")
member2=Member("Kenneth","BMW002")
library.addMember(member1)
library.addMember(member2)
library.lend(member1,"Atomic Habits")
library.lend(member2,"48 Laws Of Power")

#display available books
library.available_books()

#returning a book
#library.returnBook(member1,"Atomic Habits")
library.returnBook(member2,"48 Laws Of Power")

#display Available books again
library.available_books()
