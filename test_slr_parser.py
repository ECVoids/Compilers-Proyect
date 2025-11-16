from grammar_parser import Grammar
from first_follow import compute_first, compute_follow
from slr_table import build_slr_table
from slr_parser import slr_parse, trace_slr_parse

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

print("\nProbando cadena:")
cadena = "adbbcc$"  # Ajusta con tu gramática real

print("Resultado:", "yes" if slr_parse(cadena, ACTION, GOTO, g) else "no")

print("\n--- Trazado completo ---")
trace_slr_parse(cadena, ACTION, GOTO, g)
