from plib2 import *
from d2jgen import *
import actions

with open("test.txt", "r", encoding="utf-8") as f:
    stest = f.read()
    parse_set_input (stest)
    begin ("test")
    ok = Main ()
    if ok:
        accept ("test")
        for pair in  parse_get_actions ():
            f = actions.lookup (pair.name)
            f (pair.text)
    else:
        fail ("test")
        print (f'fail')
    pbuffrepr ("leftovers: ")
    
