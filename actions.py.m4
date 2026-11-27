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
    pass
def strchar_action (s):
    pass
def keystring_action (s):
    pass
def emptyString_action (s):
    pass
def number_action (s):
    pass

include(`adict.py')

def lookup (name):
    return action_dict [name]
