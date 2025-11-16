# ----------------------------------------------------------
# Module: ll1_table.py  (versión revisada y robusta)
# Purpose: Build LL(1) parsing table and detect LL(1) conflicts
# ----------------------------------------------------------

from typing import Dict, Tuple, List
from grammar_parser import Grammar, EPS


def first_of_sequence(seq: List[str], grammar: Grammar, FIRST: Dict[str, set]) -> set:
    """
    Compute FIRST of a sequence α = X1 X2 ... Xn using the FIRST sets.
    """
    result = set()

    for sym in seq:

        # terminal
        if sym not in grammar.nonterminals:
            result.add(sym)
            return result

        # nonterminal
        result |= (FIRST[sym] - {EPS})

        if EPS not in FIRST[sym]:
            return result

    # if all symbols derive epsilon
    result.add(EPS)
    return result



def build_ll1_table(grammar: Grammar, FIRST: Dict[str, set], FOLLOW: Dict[str, set]):
    """
    Builds the LL(1) parsing table as:

        table[(A, terminal)] = production  (a list of symbols)

    Returns:
        table: dict
        is_ll1: bool
        conflicts: list of strings describing conflicts
    """

    table = {}
    conflicts = []
    is_ll1 = True

    # For each production A -> α
    for A, prods in grammar.productions.items():
        for prod in prods:

            # compute FIRST(α)
            fset = first_of_sequence(prod, grammar, FIRST)

            # 1. For terminals in FIRST(α) except epsilon
            for terminal in (fset - {EPS}):

                key = (A, terminal)

                if key in table and table[key] != prod:
                    is_ll1 = False
                    conflicts.append(
                        f"[FIRST/FIRST] conflicto en celda ({A}, '{terminal}'): "
                        f"{table[key]}  vs  {prod}"
                    )
                else:
                    table[key] = prod

            # 2. Handle epsilon productions
            if EPS in fset:
                for b in FOLLOW[A]:

                    key = (A, b)

                    if key in table and table[key] != prod:
                        is_ll1 = False
                        conflicts.append(
                            f"[FIRST/FOLLOW] conflicto en celda ({A}, '{b}'): "
                            f"{table[key]}  vs  {prod}"
                        )
                    else:
                        table[key] = prod

    return table, is_ll1, conflicts



def print_ll1_table(table: Dict[Tuple[str,str], List[str]], grammar: Grammar):
    """
    Prints the LL(1) table in a readable grid form.
    """
    terminals = sorted(list(grammar.terminals) + ['$'])

    # Header
    print("      " + "  ".join(f"{t:8s}" for t in terminals))
    print("-" * (10 + 10 * len(terminals)))

    # Rows for each nonterminal
    for A in sorted(grammar.nonterminals):
        row = f"{A:5s} "
        for t in terminals:
            entry = table.get((A, t))
            if entry:
                row += " " + "".join(entry).ljust(8)
            else:
                row += " " + " ".ljust(8)
        print(row)
