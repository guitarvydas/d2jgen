def Main_action (s):
    print (f'Main {s}')
def Array_action (s):
    print (f'Array {s}')
def Object_action (s):
    print (f'Object {s}')
def KV_action (s):
    print (f'KV {s}')
def string_action (s):
    print (f'string {s}')
def strchar_action (s):
    print (f'strchar {s}')
def keystring_action (s):
    print (f'keystring {s}')
def emptyString_action (s):
    print (f'emptyString {s}')
def number_action (s):
    print (f'number {s}')

mappings = {
    "Main" : Main_action,
    "Array" : Array_action,
    "Object" : Object_action,
    "KV" : KV_action,
    "string" : string_action,
    "strchar" : strchar_action,
    "keystring" : keystring_action,
    "emptyString" : emptyString_action,
    "number" : number_action
    }

def lookup (name):
    return mappings [name]

lookup ("Main") ("hello")
