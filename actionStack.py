from stack import *

class Pair:
    def __init__ (self, name, text):
        self.name = name
        self.text = text

class ActionStack:
    def __init__ (self):
        self.stack = Stack ()
        self.markStack = Stack ()

    def mark (self):
        # snapshot the head of the list, not the Stack object
        self.markStack.push (self.stack.top ())

    def rewind (self):
        # reset stack to last mark
        self.stack.list = self.markStack.top ()
        self.markStack.pop ()

    def accept (self, name, textstr):
        # drop mark, leave sp
        self.markStack.pop ()
        self.stack.push (Pair (name, textstr))

    def v (self):
        return self.stack
