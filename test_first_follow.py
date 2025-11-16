from grammar_parser import Grammar
from first_follow import compute_first, compute_follow

lines = [
    "S -> AB",
    "A -> aA d",
    "B -> bBc e"
]

g = Grammar.from_lines(lines)
FIRST = compute_first(g)
FOLLOW = compute_follow(g, FIRST)

print("FIRST:")
for nt, s in FIRST.items():
    print(f"  FIRST({nt}) = {s}")

print("\nFOLLOW:")
for nt, s in FOLLOW.items():
    print(f"  FOLLOW({nt}) = {s}")
