# ----------------------------------------------------------
# Module: first_follow.py
# Purpose: Compute FIRST and FOLLOW sets for a Grammar object
#          from grammar_parser.py
# ----------------------------------------------------------

from typing import Dict, Set, List
from grammar_parser import Grammar, EPS


# ----------------------------------------------------------
# FIRST( symbol )
# FIRST( sequence of symbols )
# FIRST sets for all nonterminals
# ----------------------------------------------------------

def compute_first(grammar: Grammar) -> Dict[str, Set[str]]:
    """
    Computes FIRST sets for all nonterminals of the grammar.
    Returns: dict  NT -> set of terminals and/or 'e'
    """
    FIRST = {A: set() for A in grammar.nonterminals}

    # Helper to compute FIRST of a sequence α
    def first_of_sequence(seq: List[str]) -> Set[str]:
        result = set()
        for sym in seq:
            if sym not in grammar.nonterminals:
                # terminal
                result.add(sym)
                return result
            # sym is nonterminal
            result |= (FIRST[sym] - {EPS})
            if EPS not in FIRST[sym]:
                return result
        # all can derive epsilon
        result.add(EPS)
        return result

    changed = True
    while changed:
        changed = False

        for A, prods in grammar.productions.items():
            for prod in prods:

                # compute FIRST(A) contribution from FIRST(prod)
                before = len(FIRST[A])
                seq_first = first_of_sequence(prod)
                FIRST[A] |= seq_first
                after = len(FIRST[A])

                if after > before:
                    changed = True

    return FIRST


# ----------------------------------------------------------
# FOLLOW sets
# ----------------------------------------------------------

def compute_follow(grammar: Grammar, FIRST: Dict[str, Set[str]]) -> Dict[str, Set[str]]:
    """
    Computes FOLLOW sets for all nonterminals.
    According to project, start symbol is S and should contain '$'
    """
    FOLLOW = {A: set() for A in grammar.nonterminals}
    FOLLOW[grammar.start].add('$')  # end marker for start symbol

    def first_of_sequence(seq: List[str]) -> Set[str]:
        """Compute FIRST of a sequence using FIRST table."""
        result = set()
        for sym in seq:
            if sym not in grammar.nonterminals:
                result.add(sym)
                return result
            result |= (FIRST[sym] - {EPS})
            if EPS not in FIRST[sym]:
                return result
        result.add(EPS)
        return result

    changed = True
    while changed:
        changed = False

        for A, prods in grammar.productions.items():
            for prod in prods:
                n = len(prod)
                for i, B in enumerate(prod):
                    if B in grammar.nonterminals:
                        # everything after B
                        beta = prod[i+1:]

                        before = len(FOLLOW[B])

                        if beta:
                            first_beta = first_of_sequence(beta)
                            FOLLOW[B] |= (first_beta - {EPS})

                            if EPS in first_beta:
                                FOLLOW[B] |= FOLLOW[A]
                        else:
                            # B is last in production
                            FOLLOW[B] |= FOLLOW[A]

                        after = len(FOLLOW[B])
                        if after > before:
                            changed = True

    return FOLLOW
