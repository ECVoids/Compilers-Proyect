# ----------------------------------------------------------
# Module: slr_parser.py (improved trace output)
# Purpose: SLR(1) parser with a trace formatted as:
# LINE | STACK (states) | SYMBOLS (grammar symbols) | INPUT | ACTION
# ----------------------------------------------------------

from typing import Dict, Tuple
from grammar_parser import EPS


def slr_parse(input_string: str, ACTION, GOTO, grammar) -> bool:
    """
    Parse the input_string using ACTION and GOTO tables (SLR).
    Returns True if accepted, False otherwise.
    Uses separate stacks internally (state_stack and symbol_stack).
    """

    if not input_string.endswith("$"):
        input_string += "$"

    # State stack: contains states (ints)
    state_stack = [0]

    # Symbol stack: contains grammar symbols; start with $
    symbol_stack = ["$"]

    index = 0
    a = input_string[index]

    while True:
        s = state_stack[-1]
        key = (s, a)

        if key not in ACTION:
            return False

        action = ACTION[key]

        # SHIFT
        if action[0] == "shift":
            s_next = action[1]
            # push symbol and state
            symbol_stack.append(a)
            state_stack.append(s_next)
            index += 1
            a = input_string[index]
            continue

        # REDUCE
        elif action[0] == "reduce":
            prod_str = action[1]       # e.g. "B -> bBc" or "A -> e"
            A, rhs = prod_str.split("->")
            A = A.strip()
            rhs = rhs.strip()

            if rhs == EPS:
                rhs_len = 0
            else:
                rhs_len = len(rhs)

            # Pop  |rhs| symbols and corresponding states
            for _ in range(rhs_len):
                if len(symbol_stack) > 0:
                    symbol_stack.pop()
                if len(state_stack) > 1:
                    state_stack.pop()

            # After popping, find goto from current top state
            t = state_stack[-1]
            key2 = (t, A)
            if key2 not in GOTO:
                return False
            u = GOTO[key2]

            # Push lhs and goto-state
            symbol_stack.append(A)
            state_stack.append(u)
            continue

        # ACCEPT
        elif action[0] == "accept":
            return True

        else:
            raise ValueError(f"Unknown ACTION entry: {action}")


def trace_slr_parse(input_string: str, ACTION, GOTO, grammar) -> bool:
    """
    Trace version that prints a table with columns:
    LINE | STACK (states) | SYMBOLS (symbol stack) | INPUT (remaining) | ACTION (description)
    """

    if not input_string.endswith("$"):
        input_string += "$"

    state_stack = [0]
    symbol_stack = ["$"]

    index = 0
    a = input_string[index]

    # Header
    print(f"{'LINE':>4}  {'STACK':<18}  {'SYMBOLS':<25}  {'INPUT':<20}  ACTION")
    print("-" * 90)

    line = 1
    while True:
        # Prepare columns
        stack_col = " ".join(str(s) for s in state_stack)
        symbols_col = " ".join(symbol_stack)
        input_col = input_string[index:]

        s = state_stack[-1]
        key = (s, a)

        action_desc = ""

        if key not in ACTION:
            action_desc = f"ERROR: no ACTION[{s}, {a}]"
            print(f"{line:4d}  {stack_col:<18}  {symbols_col:<25}  {input_col:<20}  {action_desc}")
            print("REJECTED")
            return False

        action = ACTION[key]

        if action[0] == "shift":
            s_next = action[1]
            action_desc = f"shift to {s_next}"
            # Print before applying action (common style)
            print(f"{line:4d}  {stack_col:<18}  {symbols_col:<25}  {input_col:<20}  {action_desc}")
            # Apply shift
            symbol_stack.append(a)
            state_stack.append(s_next)
            index += 1
            a = input_string[index]
            line += 1
            continue

        elif action[0] == "reduce":
            prod_str = action[1]   # "B -> bBc" or "A -> e"
            A, rhs = prod_str.split("->")
            A = A.strip()
            rhs = rhs.strip()
            if rhs == EPS:
                rhs_len = 0
            else:
                rhs_len = len(rhs)

            action_desc = f"reduce by {prod_str}"
            # Print current configuration before reduction
            print(f"{line:4d}  {stack_col:<18}  {symbols_col:<25}  {input_col:<20}  {action_desc}")

            # Pop rhs_len symbols and states
            for _ in range(rhs_len):
                if len(symbol_stack) > 0:
                    symbol_stack.pop()
                if len(state_stack) > 1:
                    state_stack.pop()

            # After popping, compute GOTO
            t = state_stack[-1]
            key2 = (t, A)
            if key2 not in GOTO:
                # Print failure detail and return
                action_desc2 = f"ERROR: no GOTO[{t}, {A}]"
                print(f"{'':4}  {stack_col:<18}  {symbols_col:<25}  {input_col:<20}  {action_desc2}")
                print("REJECTED")
                return False

            u = GOTO[key2]
            # push A and goto state u
            symbol_stack.append(A)
            state_stack.append(u)

            # print the goto action as a new line (since the example shows shift/reduce then goto on next line)
            line += 1
            stack_col2 = " ".join(str(s) for s in state_stack)
            symbols_col2 = " ".join(symbol_stack)
            action_desc_goto = f"GOTO {u}"
            print(f"{line:4d}  {stack_col2:<18}  {symbols_col2:<25}  {input_col:<20}  {action_desc_goto}")

            # advance line and continue (do not consume input)
            line += 1
            continue

        elif action[0] == "accept":
            action_desc = "accept"
            # Print acceptance line
            print(f"{line:4d}  {stack_col:<18}  {symbols_col:<25}  {input_col:<20}  {action_desc}")
            print("ACCEPTED")
            return True

        else:
            action_desc = f"Unknown action {action}"
            print(f"{line:4d}  {stack_col:<18}  {symbols_col:<25}  {input_col:<20}  {action_desc}")
            return False
