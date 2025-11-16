from grammar_parser import Grammar
from first_follow import compute_first, compute_follow
from ll1_table import build_ll1_table, print_ll1_table

lines = [
    "S -> AB",
    "A -> aA d",
    "B -> bBc e"
]

g = Grammar.from_lines(lines)

FIRST = compute_first(g)
FOLLOW = compute_follow(g, FIRST)

print("FIRST:")
for A in FIRST:
    print(f"  FIRST({A}) = {FIRST[A]}")

print("\nFOLLOW:")
for A in FOLLOW:
    print(f"  FOLLOW({A}) = {FOLLOW[A]}")

print("\nConstruyendo tabla LL(1)...\n")

table, ok, conflicts = build_ll1_table(g, FIRST, FOLLOW)

print("Es LL(1)?", ok)
print("Conflictos:", conflicts)
print()

print_ll1_table(table, g)
