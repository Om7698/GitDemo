class Book:
    def __init__(self, title, author):
        self.title =title
        self.author = author
                           
    def get_info(self):
        return f"Title={self.title}\nAuthor={self.author}"
class Ebook(Book):
        
    def file_size(self, title, author, files_size):
        super().__init__(title,author)
        self.files_size =int(files_size)
    def __str__(self):
        return f"Title={self.title}\nAuthor={self.author}\nFile size={self.files_size}MB"
    
b1=Ebook("German", "Alexandeer", 38)

print(b1)
    
