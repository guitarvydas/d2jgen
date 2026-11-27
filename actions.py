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


action_dict = {
    "top" : top_action,
    "Main" : Main_action,
    "Array" : Array_action,
    "Object" : Object_action,
    "KV" : KV_action,
    "string" : string_action,
    "strchar" : strchar_action,
    "keystring" : keystring_action,
    "emptyString" : emptyString_action,
    "number" : number_action,
}



def lookup (name):
    return action_dict [name]
