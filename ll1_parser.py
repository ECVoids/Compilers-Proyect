# ----------------------------------------------------------
# Module: ll1_parser.py
# Purpose: Implement a predictive LL(1) parser using the
#          LL(1) parsing table.
# ----------------------------------------------------------

from typing import Dict, List, Tuple
from grammar_parser import Grammar, EPS


def ll1_parse(input_string: str,
              grammar: Grammar,
              table: Dict[Tuple[str, str], List[str]]) -> bool:
    """
    Parses the input string using the LL(1) table.
    
    Returns:
        True  -> the string belongs to the grammar
        False -> the string is rejected
    """

    # Asegurar símbolo de fin $
    if not input_string.endswith("$"):
        input_string = input_string + "$"

    # Convert to list of characters (tokens)
    tokens = list(input_string)

    # Pila de análisis
    stack = ["$", grammar.start]  # tope al final

    # Índice del input
    i = 0

    while True:
        top = stack[-1]
        current = tokens[i]

        # Caso 1: coincidencia terminal-terminal
        if top not in grammar.nonterminals:

            if top == current:
                # hacer pop y avanzar input
                stack.pop()
                i += 1

                # aceptación
                if top == "$" and current == "$":
                    return True

            else:
                # terminal no coincide -> error
                return False

        # Caso 2: No terminal → usar tabla LL(1)
        else:
            key = (top, current)

            if key not in table:
                return False  # no hay producción válida

            production = table[key]
            stack.pop()

            # producción epsilon
            if production == [EPS]:
                # no empujamos nada
                continue

            # empujar al revés (último símbolo al final de la pila)
            for sym in reversed(production):
                stack.append(sym)


def trace_ll1_parse(input_string: str,
                    grammar: Grammar,
                    table: Dict[Tuple[str, str], List[str]]):
    """
    Igual que ll1_parse, pero imprime cada paso para depurar.
    Útil para pruebas.
    """
    if not input_string.endswith("$"):
        input_string = input_string + "$"
    tokens = list(input_string)

    stack = ["$", grammar.start]
    i = 0

    print("PILA".ljust(20), "ENTRADA".ljust(20), "ACCIÓN")
    print("-" * 60)

    while True:
        top = stack[-1]
        current = tokens[i]

        print(str(stack).ljust(20), "".join(tokens[i:]).ljust(20), end="")

        if top not in grammar.nonterminals:
            if top == current:
                print(f"match '{current}'")
                stack.pop()
                i += 1

                if top == "$" and current == "$":
                    print("ACEPTADA")
                    return True
            else:
                print(f"error: esperaba '{top}'")
                print("RECHAZADA")
                return False

        else:
            key = (top, current)

            if key not in table:
                print(f"error: no hay entrada M[{top}, {current}]")
                print("RECHAZADA")
                return False

            production = table[key]
            print(f"{top} -> {''.join(production) if production != [EPS] else EPS}")

            stack.pop()

            if production != [EPS]:
                for sym in reversed(production):
                    stack.append(sym)
