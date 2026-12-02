from __future__ import annotations
from dataclasses import dataclass

class StringPool:
    def __init__(self):
        self.pool = []
        self.dict = {}

    def intern(self, s: str) -> int:
        if s not in self.dict:
            self.dict[s] = len(self.pool)
            self.pool.append(s)
        return self.dict[s]

    def add(self, s: str) -> int:
        i = len(self.pool)
        self.pool.append(s)
        return i

    def get(self, i: int) -> str:
        return self.pool[i]

    def __len__(self) -> int:
        return len(self.pool)

    def __repr__(self) -> str:
        return f"StringPool({self.pool!r})"

class CellSpace:
    def __init__ (self):
        self.pool = []

    def insert (self, val):
        self.pool.append (val)
        return len (self.pool) - 1

    def len (self):
        return len (self.pool)

    def debug (self):
        print (f'{type(self).__name__}: {self.len ()} {self.pool}')

class ArraySpace (CellSpace):
    pass
class ObjectSpace (CellSpace):
    pass
class ObjectItemSpace (CellSpace):
    pass
class KVSpace (CellSpace):
    pass
class KeySpace (StringPool):
    pass
class StrSpace (StringPool):
    pass
class InternedStrSpace (StringPool):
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

class Sptr:
    def __init__ (self, space, i):
        self.space = space
        self.i = i
    def get (self):
        return self.space [self.i]
    def set (self, v):
        self.space [self.i] = v

class Keyptr (Sptr):
    def __init__ (self, keystring):
        global spaces
        self.i = spaces.keyspace.intern (keystring)
        self.space = spaces.keyspace
        
class Strptr (Sptr):
    def __init__ (self, strng):
        global spaces
        self.i = spaces.strspace.insert (strng)
        self.space = spaces.strspace







        

class Cell:
    def __init__ (self, kind, val, next):

    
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
