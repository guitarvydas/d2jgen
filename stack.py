class Stack:
    """A LIFO stack with O(1) snapshot and restore.

    Items are held in immutable (item, rest) tuples, so a snapshot is just
    a reference to the current head and later pushes/pops cannot change it.
    """

    def __init__ (self, items=()):
        self._head = None
        self._size = 0
        for item in items:          # last item ends up on top
            self.push (item)

    def push (self, item):
        self._head = (item, self._head)
        self._size += 1

    def pop (self):
        """Remove and return the top item."""
        item = self.top ()
        self._head = self._head [1]
        self._size -= 1
        return item

    def top (self):
        """Return the top item without removing it."""
        if self._head is None:
            raise IndexError ('stack is empty')
        return self._head [0]

    def empty (self):
        return self._size == 0

    def snapshot (self):
        return (self._head, self._size)

    def restore (self, snap):
        self._head, self._size = snap

    def __len__ (self):             # also makes an empty stack falsy
        return self._size

    def __iter__ (self):            # top to bottom, non-destructive
        node = self._head
        while node is not None:
            item, node = node
            yield item

    def __repr__ (self):            # bottom to top, like a list
        return f'Stack({list (self) [::-1]!r})'
