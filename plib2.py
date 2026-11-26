import actionStack
from stack import Stack

## builtins
debugprogress = False
debugtrace = False

WHITESPACE = (" ", ",", "\n", "\t")

def declare (bool):
    return bool

class StringBuffer:
    def __init__ (self):
        self.set_input ("")
    def set_input (self, s):
        self.buff = s
        self.bx = 0
        self.marks = Stack ()
    def push_mark (self):
        self.marks.push (self.bx)
    def pop_mark (self):
        return self.marks.pop ()
    def rewind (self):
        self.bx = self.marks.pop ()
    def accept_char (self):
        self.bx += 1
    def empty (self):
        return self.bx >= len (self.buff)
    def is_space (self):
        return not self.empty () and self.buff [self.bx] in WHITESPACE
    def look (self):
        if self.empty ():
            raise Exception ('look called on empty input buffer')
        return self.buff [self.bx]
    def buffrepr (self):
        text = self.buff [self.bx : self.bx + 10]
        text = text.replace ('\n', '⤶').replace (' ', '␣').replace ('\t', '⇢')
        return f"<{self.bx}>{text}"
    def parse_char (self, c):
        if not self.empty () and c == self.buff [self.bx]:
            self.accept_char ()
            return True
        return False

class Indentation:
    def __init__ (self):
        self.indent = 0
        self.prefix = ''
    def ind (self):
        self.indent += 1
    def out (self):
        self.indent -= 1
    def pr (self):
        if debugprogress or debugtrace:
            print (" " * self.indent, end="")
            print (self.prefix, end="")

buffer = StringBuffer ()
indent = Indentation ()
astack = actionStack.ActionStack ()

def parse_debug_prefix (s):
    indent.prefix = s

def pbuffrepr (s):
    print (f'{s}{buffer.buffrepr()}')

def fail (s):
    indent.out ()
    indent.pr ()
    if debugprogress:
        print (f'fail {s} {buffer.buffrepr()}')
    elif debugtrace:
        print (f'fail {s}')
    buffer.rewind ()
    astack.rewind ()
    return False

def begin (s):
    indent.pr ()
    indent.ind ()
    if debugprogress:
        print (f'begin {s} {buffer.buffrepr()}')
    elif debugtrace:
        print (f'begin {s}')
    buffer.push_mark ()
    astack.mark ()

def accept (rulename):
    indent.out ()
    indent.pr ()
    prev = buffer.pop_mark ()
    text = buffer.buff [prev : buffer.bx]
    astack.accept (rulename, text)
    if debugprogress or debugtrace:
        print (f'accept {rulename} {text}')
    return True

def debug (name, s):
    indent.pr ()
    indent.ind ()
    if debugprogress:
        print (f'{name} {s} {buffer.buffrepr()}')
    elif debugtrace:
        print (f'{name} {s}')

def parse_string (s):
    # all or nothing: consume s only if the whole of it matches
    if buffer.buff.startswith (s, buffer.bx):
        buffer.bx += len (s)
        return True
    return False

def any ():
    if buffer.empty ():
        return False
    buffer.accept_char ()
    return True

def parse_upto (c):
    while not buffer.empty ():
        if c == buffer.look ():
            return True
        buffer.accept_char ()
    return False

def parse_range (first, last):
    if not buffer.empty () and first <= buffer.look () <= last:
        buffer.accept_char ()
        return True
    return False

def parse_ignoring (f):
    while buffer.is_space ():
        buffer.accept_char ()
    r = f ()
    while buffer.is_space ():
        buffer.accept_char ()
    return r

def parse_one_or_more (f):
    parse_debug_prefix ('+')
    matched = f ()
    if matched:
        while f ():
            pass
    parse_debug_prefix ('')
    return matched

def parse_either (flist):
    parse_debug_prefix ('|')
    for f in flist:
        if f ():
            parse_debug_prefix ('')
            return True
    parse_debug_prefix ('')
    return False

def parse_set_input (s):
    buffer.set_input (s)

def parse_get_actions ():
    return astack.action_list ()

