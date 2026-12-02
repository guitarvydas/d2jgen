from pools import *
from stack import *
dstack = Stack ()

def top_action (s):
    pass
def Main_action (s):
    print (f'Main {s.strip()}')
def Array_action (s):
    print (f'Array {s.strip()}')
def Object_action (s):
    print (f'Object {s.strip()}')
def KV_action (s):
    print (f'KV {s.strip()}')
def string_action (_):
    pass
def strchar_action (s):
    pass
def keystring_action (s):
    global dstack
    pptr = KeyPtr (s)
    dstack.push (pptr)
def valuestring_action (s):
    global dstack
    pptr = StrPtr (s)
    dstack.push (pptr)
def emptyString_action (_):
    global dstack
    dstack.pop ()
    pptr = InternedStrPtr ("")
    dstack.push (pptr)
def number_action (s):
    global dstack
    pptr = ImmediateInt (int (s))
    dstack.push (pptr)

def olb_action (_):
    dstack.push ("{")
def orb_action (_):
    dstack.push ("}")
def alb_action (_):
    dstack.push ("[")
def arb_action (_):
    dstack.push ("]")


include(`adict.py')

def lookup (name):
    return action_dict [name]

def actions_debug ():
    print ()
    pools.debug ()
    print ()
    print (list (dstack))
