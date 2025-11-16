from grammar_parser import Grammar

lines = [
    "S -> AB",
    "A -> aA d",
    "B -> bBc e"
]

g = Grammar.from_lines(lines)
g.debug_print()
