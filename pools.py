from __future__ import annotations
from dataclasses import dataclass

class GenericSpace:
    def __init__ (self):
        self.list = []

    def insert (self, val):
        self.list.append (val)
        return len (self.list) - 1

    def getvalue (self, i):
        return self.list [i].value ()

    def getnext (self, i):
        return self.list [i].next ()

    def len (self):
        return len (self.list)

    def debug (self):
        print (f'{type(self).__name__}: {self.len ()} {self.list}')

class ArraySpace (GenericSpace):
    pass
class ObjectSpace (GenericSpace):
    pass
class ObjectItemSpace (GenericSpace):
    pass
class KVSpace (GenericSpace):
    pass
class KeySpace (GenericSpace):
    pass
class StrSpace (GenericSpace):
    pass
class InternedStrSpace (GenericSpace):
    pass

class Spaces:
    def __init__ (self):
        self.arrayspace = ArraySpace ()
        self.objectspace = ObjectSpace ()
        self.objectitemspace = ObjectItemSpace ()
        self.kvspace = KVSpace ()
        self.keyspace = KeySpace ()
        self.strspace = StrSpace ()
        self.internedstrspace = InternedStrSpace ()
        # ints are immediate, so no space required

    def debug (self):
        print ("*spaces*")
        self.arrayspace.debug ()
        self.objectspace.debug ()
        self.objectitemspace.debug ()
        self.kvspace.debug ()
        self.keyspace.debug ()
        self.strspace.debug ()
        self.internedstrspace.debug ()
        

spaces = Spaces ()

@dataclass
class Cell:
    kind: str
    value: Cell | str | int | None
    next: Cell | None

class Sptr:
    def __init__ (self, kind, val, next):
        global spaces
        self.c = Cell (None, None, None)
        self.c.kind = kind
        self.c.next = next
        if kind == "Array":
            self.c.value = spaces.arrayspace.insert (val)
        elif kind == "Object":
            self.c.value = spaces.objectspace.insert (val)
        elif kind == "ObjectItem":
            self.c.value = spaces.objectitemspace.insert (val)
        elif kind == "KV":
            self.c.value = spaces.kvspace.insert (val)
        elif kind == "Key":
            self.c.value = spaces.keyspace.insert (val)
        elif kind == "Str":
            self.c.value = spaces.strspace.insert (val)
        elif kind == "InternedStr":
            self.c.value = spaces.internedstrspace.insert (val)
        elif kind == "Int":
            self.c.value = val
        else:
            raise Exception (f"internal error in Sptr ({kind}, {val}, {next})")

    def __repr__ (self):
        return f'{self.c.kind}'

def pools_debug ():
    global spaces
    spaces.debug ()
