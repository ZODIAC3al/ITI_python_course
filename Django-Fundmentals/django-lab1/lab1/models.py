class Book:
    _books = []
    _next_id = 1

    def __init__(self, title, pages, id=None):
        if id is None:
            self.id = Book._next_id
            Book._next_id += 1
        else:
            self.id = id
        self.title = title
        self.pages = pages

    def __str__(self):
        return self.title

    @classmethod
    def all(cls):
        return cls._books

    @classmethod
    def get(cls, id):
        for book in cls._books:
            if book.id == id:
                return book
        return None

    @classmethod
    def filter(cls, **kwargs):
        results = cls._books[:]
        for key, value in kwargs.items():
            results = [b for b in results if getattr(b, key) == value]
        return results

    def save(self):
        if self.id:
            for i, book in enumerate(Book._books):
                if book.id == self.id:
                    Book._books[i] = self
                    return
        Book._books.append(self)

    def delete(self):
        Book._books = [b for b in Book._books if b.id != self.id]