from plib2 import *
from d2jgen import *
import actions

with open("test.txt", "r", encoding="utf-8") as f:
    stest = f.read()
    parse_set_input (stest)
    begin ("test")
    ok = toprule ()
    if ok:
        accept ("test")
        actions = parse_get_actions ()
        for pair in actions:
            print (pair.name, repr (pair.text))
    else:
        fail ("test")
        print (f'fail', end='')
    pbuffrepr ("leftovers: ")
    
