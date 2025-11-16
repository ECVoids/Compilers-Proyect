from grammar_parser import Grammar
from first_follow import compute_first, compute_follow
from slr_table import build_slr_table

lines = [
    "S -> AB",
    "A -> aA d",
    "B -> bBc e"
]

g = Grammar.from_lines(lines)

FIRST = compute_first(g)
FOLLOW = compute_follow(g, FIRST)

ACTION, GOTO, is_slr, conflicts, states = build_slr_table(g, FIRST, FOLLOW)

print("¿Es SLR(1)?", is_slr)
print("Conflictos:", conflicts)
print("\nACTION:")
for k, v in ACTION.items():
    print(k, "=>", v)

print("\nGOTO:")
for k, v in GOTO.items():
    print(k, "=>", v)
