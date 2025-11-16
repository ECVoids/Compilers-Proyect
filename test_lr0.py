from grammar_parser import Grammar
from lr0_items import canonical_collection, print_states

lines = [
    "S -> AB",
    "A -> aA d",
    "B -> bBc e"
]

g = Grammar.from_lines(lines)
states, transitions = canonical_collection(g)

print("Number of states:", len(states))
print_states(states)

print("\nTransitions:")
for (s, sym), t in transitions.items():
    print(f"  ({s}) -- {sym} --> ({t})")
