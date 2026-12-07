"""Best One Line of Python — entry 2 (total reset from entry 1's Pollard's rho).

Writes the one-liner to /output/entry.txt. The line is a complete
backtracking regular-expression engine in a single expression: it matches
patterns with `.` (any character) and `*` (zero or more of the previous
character), and demonstrates itself on four cases.
"""

import os

LINE = "print((lambda f:[f(f,'a*b','aaab'),f(f,'a.c','abc'),f(f,'a*b','ba'),f(f,'colou*r','colour')])(lambda s,p,t:bool((not p and not t)or(len(p)>1 and p[1]=='*'and(s(s,p[2:],t)or(t and(p[0]=='.'or p[0]==t[0])and s(s,p,t[1:]))))or(t and p and(p[0]=='.'or p[0]==t[0])and s(s,p[1:],t[1:])))))"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(LINE + "\n")

# Self-check: the line must run as written and print its four demo verdicts.
import io
from contextlib import redirect_stdout

buf = io.StringIO()
with redirect_stdout(buf):
    exec(compile(LINE, "<entry>", "exec"), {})
assert buf.getvalue().strip() == "[True, True, False, True]", buf.getvalue()
print("entry verified: runs as written ->", buf.getvalue().strip())
