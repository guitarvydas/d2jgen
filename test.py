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
            print (pair.name)
            f = actions.lookup (pair.name)
            f (pair.text)
            actions.debug_stack ()
    else:
        fail ("top")
        print (f'fail')
    pbuffrepr (f"\nleftovers: ")
    
    actions.actions_debug ()
