# ----------------------------------------------------------
# Module: slr_table.py
# Purpose: Build ACTION and GOTO tables for SLR(1)
# ----------------------------------------------------------

from typing import Dict, Tuple, List
from grammar_parser import Grammar, EPS
from lr0_items import Item, canonical_collection
from first_follow import compute_follow


def build_slr_table(grammar: Grammar, FIRST, FOLLOW=None):
    """
    Devuelve:
        ACTION: dict[(state, terminal)] = ('shift', j) | ('reduce', A, rhs) | ('accept')
        GOTO:   dict[(state, nonterminal)] = j
        is_slr: bool
        conflicts: list de strings describiendo problemas
    """

    # FOLLOW solo si no fue pasado
    if FOLLOW is None:
        FOLLOW = compute_follow(grammar, FIRST)

    # Obtener los estados LR(0) y las transiciones
    states, transitions = canonical_collection(grammar)

    ACTION = {}
    GOTO = {}
    conflicts = []

    # El símbolo inicial aumentado
    augmented_start = "S'"
    start_production = (augmented_start, (grammar.start,))

    # Recorrer cada estado
    for i, state in enumerate(states):
        for item in state:

            # Caso 1: item S' -> S ·  => accept
            if item.lhs == augmented_start and item.is_complete():
                key = (i, "$")
                if key in ACTION:
                    conflicts.append(f"conflicto en estado {i}: ya existe acción para $")
                else:
                    ACTION[key] = ("accept",)
                continue

            next_sym = item.next_symbol()

            # --------------- SHIFT ---------------
            # A -> α · a β
            if next_sym and next_sym in grammar.terminals:
                # mover a estado destino
                if (i, next_sym) in transitions:
                    j = transitions[(i, next_sym)]
                    key = (i, next_sym)

                    if key in ACTION and ACTION[key] != ("shift", j):
                        conflicts.append(
                            f"Shift/?? conflicto en estado {i}, símbolo {next_sym}"
                        )
                    else:
                        ACTION[key] = ("shift", j)

            # --------------- REDUCE ---------------
            # A -> α ·
            if item.is_complete() and item.lhs != augmented_start:
                A = item.lhs
                rhs = item.rhs  # tupla de símbolos

                for b in FOLLOW[A]:
                    key = (i, b)
                    if key in ACTION:
                        prev = ACTION[key]
                        conflicts.append(
                            f"Reduce conflicto en estado {i}, con {b}: {prev} vs reduce {A}->{rhs}"
                        )
                    else:
                        prod_str = A + " -> " + ( "".join(rhs) if rhs else EPS )
                        ACTION[key] = ("reduce", prod_str)  

            # --------------- GOTO ---------------
            # Para goto con no terminales
        for A in grammar.nonterminals:
            key = (i, A)
            if key in transitions:
                GOTO[key] = transitions[key]

    is_slr = (len(conflicts) == 0)

    return ACTION, GOTO, is_slr, conflicts, states
