from grammar_parser import Grammar
from first_follow import compute_first, compute_follow
from ll1_table import build_ll1_table
from ll1_parser import ll1_parse, trace_ll1_parse

lines = [
    "S -> AB",
    "A -> aA d",
    "B -> bBc e"
]

g = Grammar.from_lines(lines)
FIRST = compute_first(g)
FOLLOW = compute_follow(g, FIRST)
table, ok, conf = build_ll1_table(g, FIRST, FOLLOW)

print("Es LL(1)?", ok)

print("\nTest 1: 'adbc'")
print("Resultado:", "yes" if ll1_parse("adbc$", g, table) else "no")

print("\nTrazado completo:")
trace_ll1_parse("adbc$", g, table)
