from plib2 import *
from d2jgen import *
import actions

with open("test.txt", "r", encoding="utf-8") as f:
    stest = f.read()
    parse_set_input (stest)
    begin ("top")
    ok = Main ()
    if ok:
        accept ("top")
        for pair in reversed (list (parse_get_actions ())):
            f = actions.lookup (pair.name)
            f (pair.text)
            if not pair.name == "strchar":
                print (pair.name)
    else:
        fail ("top")
        print (f'fail')
    pbuffrepr (f"\nleftovers: ")
    
    actions.debug_stack ()
