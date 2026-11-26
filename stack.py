class Cell:
    def __init__ (self, car, cdr):
        self.car = car
        self.cdr = cdr

class Stack:
    def __init__ (self):
        self.list = Cell (None, None)

    def push (self, item):
        self.list = Cell (item, self.list)

    def pop (self):
        self.list = self.list.cdr

    def top (self):
        return self.list

    def empty (self):
        return self.list.cdr == None

