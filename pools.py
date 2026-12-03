from __future__ import annotations
from dataclasses import dataclass
import sys

verbose = True

@dataclass
class Cell:
    kind: str
    value: PoolPtr | int | None
    next: PoolPtr | None

class BasicPool:
    def __init__ (self):
        self.pool = []
    def insert (self, item):
        self.pool.append (item)
        return len (self.pool) - 1
    def get (self, i):
        return self.pool [i]
    def __len__ (self):
        return len (self.pool)
    def debug (self):
        print (f'{type (self).__name__}: {len (self)} {self.pool}')

class BasicCellPool (BasicPool):
    pass

class BasicStringPool (BasicPool):
    def __init__ (self):
        super ().__init__ ()
        self.index = {}
    def intern (self, s):
        if s not in self.index:
            self.index [s] = self.insert (s)
        return self.index [s]

class ArrayPool (BasicCellPool): pass
class ObjectPool (BasicCellPool): pass
class ObjectItemPool (BasicCellPool): pass
class KVPool (BasicCellPool): pass
class KeyPool (BasicStringPool): pass
class StrPool (BasicStringPool): pass
class InternedStrPool (BasicStringPool): pass

class Pools:
    def __init__ (self):
        self.arraypool = ArrayPool ()
        self.objectpool = ObjectPool ()
        self.objectitempool = ObjectItemPool ()
        self.kvpool = KVPool ()
        self.keypool = KeyPool ()
        self.strpool = StrPool ()
        self.internedstrpool = InternedStrPool ()
        # ints are immediate, so no pool required

    def debug (self):
        print ("*pools*")
        for p in (self.arraypool, self.objectpool, self.objectitempool,
                  self.kvpool, self.keypool, self.strpool,
                  self.internedstrpool):
            p.debug ()

pools = Pools ()

class PoolPtr:
    def __init__ (self, pool, i):
        self.pool = pool
        self.i = i
    def get (self):
        return self.pool.get (self.i)
    def __eq__ (self, other):
        return (isinstance (other, PoolPtr)
                and self.pool is other.pool and self.i == other.i)
    def __hash__ (self):
        return hash ((id (self.pool), self.i))
    def __repr__ (self):
        name = type (self).__name__
        if "Ptr" in name:
            if verbose:
                return f'{name.replace ("Ptr", "")}[{self.i}]({self.get ()})'
            else:
                return f'{name.replace ("Ptr", "")}[{self.i}]'
        else:
            return f'{self.i}'

class KeyPtr (PoolPtr):
    def __init__ (self, keystring):
        pool = pools.keypool
        super ().__init__ (pool, pool.intern (keystring))

class StrPtr (PoolPtr):
    def __init__ (self, strng):
        pool = pools.strpool
        super ().__init__ (pool, pool.insert (strng))
        
class InternedStrPtr (PoolPtr):
    def __init__ (self, strng):
        pool = pools.internedstrpool
        super ().__init__ (pool, pool.intern (strng))

class ArrayPtr (PoolPtr):
    def __init__ (self, kvOrObjectPtr):
        pool = pools.arraypool
        super ().__init__ (pool, pool.insert (kvOrObjectPtr))

class ObjectPtr (PoolPtr):
    def __init__ (self, itemPtr):
        pool = pools.objectpool
        super ().__init__ (pool, pool.insert (itemPtr))

class ObjectItemPtr (PoolPtr):
    def __init__ (self, kvPtr, next):
        pool = pools.objectitempool
        c = Cell ("ObjectItem", kvPtr, next)
        super ().__init__ (pool, pool.insert (c))

class KvPtr (PoolPtr):
    def __init__ (self, key, valPtrOrInt):
        pool = pools.kvpool
        c = Cell ("KV", key, valPtrOrInt)
        super ().__init__ (pool, pool.insert (c))

class ImmediateInt (PoolPtr):
    def __init__ (self, n):
        super ().__init__ (None, n)

