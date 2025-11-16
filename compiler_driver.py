# ----------------------------------------------------------
# Module: compiler_driver.py (tracing per input string)
# ----------------------------------------------------------

from grammar_parser import Grammar
from first_follow import compute_first, compute_follow
from ll1_table import build_ll1_table
from ll1_parser import ll1_parse, trace_ll1_parse
from slr_table import build_slr_table
from slr_parser import slr_parse, trace_slr_parse
from lr0_items import print_states


def load_grammar_from_file(path: str) -> Grammar:
    with open(path, "r") as f:
        lines = [line.strip() for line in f if line.strip()]
    return Grammar.from_lines(lines)


def print_ll1_table(table):
    print("\n--- LL(1) TABLE ---")
    for (A, a), prod in table.items():
        rhs = "".join(prod)
        print(f"M[{A}, {a}] = {rhs}")


def print_slr_table(ACTION, GOTO):
    print("\n--- ACTION TABLE ---")
    for (st, sym), val in ACTION.items():
        print(f"ACTION[{st}, {sym}] = {val}")

    print("\n--- GOTO TABLE ---")
    for (st, nt), val in GOTO.items():
        print(f"GOTO[{st}, {nt}] = {val}")


def main():
    # Load grammar
    path = input("Enter grammar file: ").strip()
    grammar = load_grammar_from_file(path)

    # FIRST & FOLLOW
    FIRST = compute_first(grammar)
    FOLLOW = compute_follow(grammar, FIRST)

    print("\n--- FIRST sets ---")
    for A, s in FIRST.items():
        print(f"FIRST({A}) = {s}")

    print("\n--- FOLLOW sets ---")
    for A, s in FOLLOW.items():
        print(f"FOLLOW({A}) = {s}")

    # Build LL(1)
    ll1_table, is_ll1, ll1_conflicts = build_ll1_table(grammar, FIRST, FOLLOW)

    print("\n=== LL(1) Analysis ===")
    print("Is LL(1)?", is_ll1)
    if ll1_conflicts:
        print("Conflicts:", ll1_conflicts)
    else:
        print_ll1_table(ll1_table)

    # Build SLR(1)
    ACTION, GOTO, is_slr, slr_conflicts, states = build_slr_table(grammar, FIRST, FOLLOW)

    print("\n=== SLR(1) Analysis ===")
    print("Is SLR(1)?", is_slr)
    if slr_conflicts:
        print("Conflicts:", slr_conflicts)
    else:
        print_slr_table(ACTION, GOTO)

    print("\n--- LR(0) STATES ---")
    print_states(states)

    # ---------------- CASE 4 ----------------
    if not is_ll1 and not is_slr:
        print("\nGrammar is neither LL(1) nor SLR(1).")
        return

    # ---------------- CASE 2 ----------------
    if is_ll1 and not is_slr:
        print("\nGrammar is LL(1).")
        while True:
            w = input().strip()
            if w == "":
                break
            # Show trace table for this string, then print yes/no
            trace_ll1_parse(w, grammar, ll1_table)
            ok = ll1_parse(w, grammar, ll1_table)
            print("yes" if ok else "no")
        return

    # ---------------- CASE 3 ----------------
    if is_slr and not is_ll1:
        print("\nGrammar is SLR(1).")
        while True:
            w = input().strip()
            if w == "":
                break
            # Show trace table for this string, then print yes/no
            trace_slr_parse(w, ACTION, GOTO, grammar)
            ok = slr_parse(w, ACTION, GOTO, grammar)
            print("yes" if ok else "no")
        return

    # ---------------- CASE 1 ----------------
    # Grammar is both LL(1) and SLR(1)
    while True:
        print("\nSelect a parser (T: for LL(1), B: for SLR(1), Q: quit):")
        opt = input().strip().upper()

        if opt == "Q":
            return

        elif opt == "T":
            # LL(1) parsing loop with trace per string
            while True:
                w = input().strip()
                if w == "":
                    break
                trace_ll1_parse(w, grammar, ll1_table)
                ok = ll1_parse(w, grammar, ll1_table)
                print("yes" if ok else "no")

        elif opt == "B":
            # SLR(1) parsing loop with trace per string
            while True:
                w = input().strip()
                if w == "":
                    break
                trace_slr_parse(w, ACTION, GOTO, grammar)
                ok = slr_parse(w, ACTION, GOTO, grammar)
                print("yes" if ok else "no")

        else:
            continue


if __name__ == "__main__":
    main()
