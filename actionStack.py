from dataclasses import dataclass

from stack import Stack

@dataclass
class Pair:
    name: str
    text: str

class ActionStack:
    def __init__ (self):
        self.stack = Stack ()
        self.markStack = Stack ()

    def mark (self):
        self.markStack.push (self.stack.snapshot ())

    def rewind (self):
        # reset stack to last mark
        self.stack.restore (self.markStack.pop ())

    def accept (self, name, textstr):
        # drop mark, keep what was pushed since it
        self.markStack.pop ()
        self.stack.push (Pair (name, textstr))

    def action_list (self):
        return self.stack
