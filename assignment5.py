class Book:
    def __init__(self, title, pages):
        self.title, self.pages, self._current = title, pages, 0

    def read(self, p):
        self._current += p
        print(f"{self.title}: page {min(self._current, self.pages)}/{self.pages}")

class EBook(Book):
    def download(self):
        print(f"Downloading '{self.title}'...")

    # Polymorphism: override read()
    def read(self, p):
        self._current += p
        print(f"{self.title} (EBook): read {p} pages, now at page {min(self._current, self.pages)}/{self.pages}")

# Create objects
b1 = Book("Purple Hibiscus", 307)
b2 = EBook("Americanah", 477)

# Use methods
b1.read(50)     # Book read method
b2.download()   # EBook specific method
b2.read(100)    # EBook overridden read method (polymorphism)


class Vehicle:
    def __init__(self, name):
        self.name = name
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        print(f"{self.name} is driving 🚗")

class Plane(Vehicle):
    def move(self):
        print(f"{self.name} is flying ✈️")

class Boat(Vehicle):
    def move(self):
        print(f"{self.name} is sailing ⛴️")

# Objects
for v in [Car("Toyota"), Plane("Boeing 747"), Boat("Titanic")]:
    v.move()
