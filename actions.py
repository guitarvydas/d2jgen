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
def string_action (s):
    global dstack
    dstack.push (s)
def strchar_action (s):
    pass
def keystring_action (_):
    global dstack
    s = dstack.pop ()
    sptr = Sptr ("Key", s, None)
    dstack.push (sptr)
def valuestring_action (_):
    global dstack
    s = dstack.pop ()
    sptr = Sptr ("Str", s, None)
    dstack.push (sptr)
def emptyString_action (_):
    global dstack
    dstack.pop ()
    sptr = Sptr ("InternedStr", "", None)
    dstack.push (sptr)
def number_action (s):
    global dstack
    sptr = Sptr ("Int", int (s), None)
    dstack.push (sptr)



action_dict = {
    "top" : top_action,
    "Main" : Main_action,
    "Array" : Array_action,
    "Object" : Object_action,
    "KV" : KV_action,
    "string" : string_action,
    "strchar" : strchar_action,
    "keystring" : keystring_action,
    "valuestring" : valuestring_action,
    "emptyString" : emptyString_action,
    "number" : number_action,
}



def lookup (name):
    return action_dict [name]
