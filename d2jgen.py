from plib2 import *
import sys
def toprule ():
    begin ("toprule")
    bp_lex1=declare(False)
    v2=declare(False)
    bp_4 = declare (False)
    v3 = declare (None)
    if not bp_4:
        v3 = parse_string ("a")
        bp_4 = not v3
    if not bp_4:
        v3 = parse_string ("b")
        bp_4 = not v3
    v2 = v3
    bp_lex1 = v3
    if v2:
        return accept ("toprule")
    else:
        return fail ("toprule")
