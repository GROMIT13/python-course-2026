from random import randint


class RandomQueue:

    def __init__(self, size=10):   # wersja z ograniczeniem na rozmiar
        if size <= 0:
            raise ValueError("Kolejka musi być większa od 0")
        self.items = size * [None]      
        self.n = 0
        self.size = size

    def insert(self, item):         # wstawia element w czasie O(1)
        if self.is_full():
            raise ValueError("Kolejka jest pełna")
        self.items[self.n] = item
        self.n += 1

    def remove(self):    # zwraca losowy element w czasie O(1)
        if self.is_empty():
            raise IndexError("Kolejka jest pusta")
        self.n -= 1
        random_id = randint(0,self.n)
        self.items[random_id], self.items[self.n] = self.items[self.n], self.items[random_id]
        data = self.items[self.n]
        self.items[self.n] = None
        return data

    def is_empty(self):
        return self.n == 0

    def is_full(self):
        return self.size == self.n

    def clear(self):        # czyszczenie listy
        self.items = self.size * [None]
        self.n = 0
