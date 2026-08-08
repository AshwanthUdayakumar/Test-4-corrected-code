from abc import ABC,abstractmethod
class Person(ABC):
    def __init__(self,name,id):
        self.name=name
        self.__id=id
    @abstractmethod
    def display(self):pass
class Book:
    def __init__(self,name,author,id):
        self.name=name
        self.author=author
        self.__id=id
        self.__available=True
    def borrow(self):
        if self.__available:self.__available=False;print("Book borrowed.")
        else:print("Book already borrowed.")
    def return_book(self):
        if not self.__available:self.__available=True;print("Book returned.")
        else:print("Book already available.")
    def book_status(self):
        print("Available" if self.__available else "Borrowed")
    def display(self):
        print(f"ID:{self.__id}|Name:{self.name}|Author:{self.author}|Status:",end="")
        self.book_status()
    def __str__(self):return self.name
    def __eq__(self,other):return self.__id==other.__id
class Member(Person):
    def display(self):print(f"Member:{self.name}")
class Library:
    def __init__(self):self.__books=[]
    def add(self,book):self.__books.append(book);print("Book added.")
    def find(self,id):
        for book in self.__books:
            if book._Book__id==id:return book
        print("Book not found.")
    def borrow(self,id):
        book=self.find(id)
        if book:book.borrow()
    def return_book(self,id):
        book=self.find(id)
        if book:book.return_book()
    def book_status(self,id):
        book=self.find(id)
        if book:book.book_status()
    def display(self):
        for book in self.__books:book.display()
library=Library()
while True:
    print("\n1.Add 2.Borrow 3.Return 4.Status 5.Display 6.Exit")
    c=input("Choice:")
    if c=="1":
        library.add(Book(input("Name:"),input("Author:"),input("ID:")))
    elif c=="2":library.borrow(input("ID:"))
    elif c=="3":library.return_book(input("ID:"))
    elif c=="4":library.book_status(input("ID:"))
    elif c=="5":library.display()
    elif c=="6":break
    else:print("Invalid choice.")