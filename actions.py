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
    "olb" : olb_action,
    "orb" : orb_action,
    "alb" : alb_action,
    "arb" : arb_action,
}



def lookup (name):
    return action_dict [name]

def actions_debug ():
    print ()
    pools.debug ()
    print ()
    print (list (dstack))
