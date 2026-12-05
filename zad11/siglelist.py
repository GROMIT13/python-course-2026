from node import Node

class SingleList:
    """Klasa reprezentująca całą listę jednokierunkową."""

    def __init__(self):
        self.length = 0   # nie trzeba obliczać za każdym razem
        self.head = None
        self.tail = None

    def is_empty(self):
        #return self.length == 0
        return self.head is None

    def count(self):   # tworzymy interfejs do odczytu
        return self.length

    def insert_head(self, node):
        if self.head:   # dajemy na koniec listy
            node.next = self.head
            self.head = node
        else:   # pusta lista
            self.head = self.tail = node
        self.length += 1

    def insert_tail(self, node):   # klasy O(1)
        if self.head:   # dajemy na koniec listy
            self.tail.next = node
            self.tail = node
        else:   # pusta lista
            self.head = self.tail = node
        self.length += 1

    def remove_head(self):   # klasy O(1)
        if self.is_empty():
            raise ValueError("pusta lista")
        node = self.head
        if self.head == self.tail:   # self.length == 1
            self.head = self.tail = None
        else:
            self.head = self.head.next
        node.next = None   # czyszczenie łącza
        self.length -= 1
        return node   # zwracamy usuwany node

    def remove_tail(self): # klasy O(n)
        if self.is_empty():
            raise ValueError("pusta lista") 
        node = self.head
        if self.head == self.tail:
            self.head = self.tail = None
            self.length -= 1
            return node;

        while(node.next != self.tail):
            node = node.next

        self.tail = node
        node = self.tail.next
        self.tail.next = None
        self.length -= 1
        return node

        # Zwraca cały węzeł, skraca listę.
        # Dla pustej listy rzuca wyjątek ValueError.

    def join(self, other):   # klasy O(1)
        if self is other:
            return self
        if other.is_empty():
            return self;
        if self.is_empty():
            self.length = other.length
            self.head = other.head
            self.tail = other.tail
            other.clear()
            return self

        self.length += other.length
        self.tail.next = other.head
        self.tail = other.tail 
        other.clear()
        return self

        # Węzły z listy other są przepinane do listy self na jej koniec.
        # Po zakończeniu operacji lista other ma być pusta.

    def clear(self):   # czyszczenie listy
        self.head = None
        self.tail = None
        self.length = 0

    def to_array(self):
        arr = []
        node = self.head
        while node is not None:
            arr.append(node.data)
            node = node.next
        return arr
