from abc import ABCMeta,abstractmethod

class book:
    def __init__(self,title,auther,isbn):
        self.__title=title
        self.__auther=auther
        self.__isbn=isbn
        self.is_borrowed=False

    @property
    def title(self):
        return self.__title
    
    @title.setter
    def title(self,new_title):
         self.title=new_title
    
    @property
    def isbn(self):
        return self.__isbn
    
    def __str__(self):
        if self .is_borrowed:
            status="borrowed"
        else:
            status="Available"
        return f"title: {self.__title},auther: {self.__auther},isbn: {self.__isbn},status: {status}"
    


class person(ABCMeta):
    def __init__(self, name,id_number):
        self.name=name
        self.id_number=id_number
    
    @abstractmethod
    def get_role(self):
        pass


class member(person):
    def __init__(self, name, id_number):
        super().__init__(name, id_number)
        self.borrowed_books=[]

    def get_role(self):
        return "member"
    
    def borrow_book(self,book):
        if not book.is_borrowed:
            book.is_borrowed=True
            self.borrowed_books.append


    def return_book(self,book):
        if book in self.borrowed_books:
            book.is_borrwed=False
            self.borrowed_books.remove


class Librarian(person):
    def get_role(self):
        return "Librarain"
    
    def add_book_to_system(self,library,book):
        library.add_book


class Library:
    total_books=0

    def __init__(self):
        self.books=[]

    def add_book(self,book):
        self.books.append
        Library.total_books+=1


    @classmethod
    def get_total_books(cls):
        return cls.add_book

    @staticmethod
    def is_valid_isbn(isbn):
        return len(str(isbn)) ==13 and str(isbn).isdigit()
    

    member=member("baraa",1)
    Librarian=Librarian("sara",2)
    
    
    people =[member,Librarian]
    for person in people:
        print(person.name,"-",person.get_role())
    




    


            



    


    
        


    

        

        
    