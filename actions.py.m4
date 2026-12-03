from pools import *
from stack import *
dstack = Stack ()

def top_action (s):
    pass
def Main_action (s):
    #print (f'Main {s.strip()}')
    pass
def Array_action (s):
    #print (f'Array {s.strip()}')
    rb = dstack.pop ()
    item = dstack.pop ()
    arrlist = ArrayPtr (item, None)
    item = dstack.pop ()
    while not item == "[":
        a = ArrayPtr (item, arrlist)
        arrlist = a
        item = dstack.pop ()
    dstack.push (arrlist)
def Object_action (s):
    #print (f'Object {s.strip()}')
    rb = dstack.pop ()
    kv = dstack.pop ()
    objectlist = ObjectPtr (kv, None)
    item = dstack.pop ()
    while not item == "{":
        obj = ObjectPtr (item, objectlist)
        objectlist = obj
        item = dstack.pop ()
    dstack.push (objectlist)
def KV_action (_):
    v = dstack.pop ()
    k = dstack.pop ()
    pptr = KvPtr (k, v)
    dstack.push (pptr)
def string_action (_):
    pass
def strchar_action (s):
    pass
def keystring_action (s):
    print (s+' ', end='')
    pptr = KeyPtr (s)
    dstack.push (pptr)
def valuestring_action (s):
    print (s+' ', end='')
    pptr = StrPtr (s)
    dstack.push (pptr)
def emptyString_action (_):
    dstack.pop ()
    pptr = InternedStrPtr ("")
    dstack.push (pptr)
def number_action (s):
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

def debug_stack ():
    print (list (dstack))
