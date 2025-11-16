# ----------------------------------------------------------
# Module: lr0_items.py
# Purpose: Construct LR(0) items, closure, goto, canonical collection
# ----------------------------------------------------------

from dataclasses import dataclass
from typing import Tuple, FrozenSet, Set, List, Dict
from grammar_parser import Grammar, EPS


@dataclass(frozen=True)
class Item:
    """
    LR(0) item A -> X1 X2 · X3 X4 represented as:
        lhs = 'A'
        rhs = ('X1','X2','X3','X4')
        dot = 2  (position of dot; between symbols; 0 <= dot <= len(rhs))
    Note: we represent epsilon productions (rhs == ['e']) as rhs == () (empty tuple).
    """
    lhs: str
    rhs: Tuple[str, ...]
    dot: int

    def next_symbol(self):
        """Return the symbol after the dot, or None if dot at end."""
        if self.dot < len(self.rhs):
            return self.rhs[self.dot]
        return None

    def is_complete(self) -> bool:
        return self.dot >= len(self.rhs)

    def advance(self):
        """Return a new Item with dot advanced by one (assumes not complete)."""
        return Item(self.lhs, self.rhs, self.dot + 1)

    def to_tuple(self):
        return (self.lhs, self.rhs, self.dot)


# -----------------------------
# Helpers
# -----------------------------
def _prod_rhs_for_items(prod: List[str]) -> Tuple[str, ...]:
    """
    Convert production RHS (list from Grammar) into tuple for Item.rhs.
    If production is [EPS], convert to empty tuple () to represent epsilon.
    Otherwise return tuple of symbols.
    """
    if prod == [EPS]:
        return tuple()
    return tuple(prod)


# -----------------------------
# closure(I)
# -----------------------------
def closure(items: Set[Item], grammar: Grammar) -> Set[Item]:
    """
    Compute closure of a set of LR(0) items.
    - items: initial set of Item
    - grammar: Grammar object
    Returns a new set with closure applied.
    """
    closure_set = set(items)
    changed = True

    while changed:
        changed = False
        # We iterate over a snapshot because closure_set grows during loop
        for it in list(closure_set):
            sym = it.next_symbol()
            # if next symbol is a nonterminal B, add all B -> · gamma
            if sym and (sym in grammar.nonterminals):
                B = sym
                # for every production B -> gamma
                for prod in grammar.productions.get(B, []):
                    rhs_tuple = _prod_rhs_for_items(prod)
                    new_item = Item(B, rhs_tuple, 0)
                    if new_item not in closure_set:
                        closure_set.add(new_item)
                        changed = True

    return closure_set


# -----------------------------
# goto(I, X)
# -----------------------------
def goto(items: Set[Item], X: str, grammar: Grammar) -> Set[Item]:
    """
    Compute GOTO(items, X): move dot over X for items where next_symbol == X,
    then return closure of the resulting set.
    """
    moved = set()
    for it in items:
        nxt = it.next_symbol()
        if nxt == X:
            moved.add(it.advance())
    return closure(moved, grammar)


# -----------------------------
# canonical_collection(grammar)
# -----------------------------
def canonical_collection(grammar: Grammar):
    """
    Build the canonical collection of LR(0) items (the states) and transitions.

    Returns:
        states: List[FrozenSet[Item]]  -- list of states (each a frozenset of Items)
        transitions: Dict[(state_idx, symbol) -> next_state_idx]
    """

    # Augmented start symbol S' -> S
    start_sym = grammar.start
    aug_start = "S'"  # using S' as augmented start; we assume it doesn't collide with others
    # Create initial item S' -> ·S
    start_rhs = (start_sym,)
    start_item = Item(aug_start, start_rhs, 0)

    # But we must ensure that augmented symbol S' productions are considered in closure.
    # We'll temporarily pretend grammar has augmented production by handling it separately.

    # Initial closure: closure({S' -> ·S}) which will add all items for S (and recursively).
    I0 = closure({start_item}, grammar)

    states: List[FrozenSet[Item]] = [frozenset(I0)]
    transitions: Dict[(int, str), int] = {}

    # symbols: union of terminals and nonterminals, but exclude EPS (epsilon)
    symbols = set(grammar.terminals) | set(grammar.nonterminals)
    # ensure $ is not treated as a grammar terminal symbol in goto construction (we won't use $ here)
    symbols.discard(EPS)

    changed = True
    while changed:
        changed = False
        for idx, state in enumerate(list(states)):
            state_items = set(state)
            for X in symbols:
                goto_set = goto(state_items, X, grammar)
                if not goto_set:
                    continue
                fr = frozenset(goto_set)
                if fr not in states:
                    states.append(fr)
                    new_idx = len(states) - 1
                    transitions[(idx, X)] = new_idx
                    changed = True
                else:
                    existing_idx = states.index(fr)
                    transitions[(idx, X)] = existing_idx

    return states, transitions


# -----------------------------
# Printing / Debug helpers
# -----------------------------
def format_item(it: Item) -> str:
    rhs_list = list(it.rhs)
    # represent epsilon as empty string
    if len(rhs_list) == 0:
        rhs_display = ""
        return f"{it.lhs} -> ·{rhs_display}"
    left = "".join(rhs_list[:it.dot])
    right = "".join(rhs_list[it.dot:])
    return f"{it.lhs} -> {left}·{right}"


def print_states(states: List[FrozenSet[Item]]):
    for i, st in enumerate(states):
        print(f"\nState {i}:")
        for it in sorted(st, key=lambda x: (x.lhs, x.rhs, x.dot)):
            print("  ", format_item(it))
