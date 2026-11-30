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
    stack_push ("str", s)
def strchar_action (s):
    pass
def keystring_action (s):
    id = lookup_interned_string (s)
    stack_pop ()
    stack_push ("interned_string", s)
def emptyString_action (s):
    stack_push ("str", "")
def number_action (s):
    stack_push ("int", int (s))

include(`adict.py')

def lookup (name):
    return action_dict [name]
