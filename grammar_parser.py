# ----------------------------------------------------------
# Module: grammar_parser.py  (versión corregida y más estricta)
# Purpose: Parse grammar input (project format) and store it
#          in a structured Grammar object for use in FIRST,
#          FOLLOW, LL(1) and SLR(1).
#
# Reglas adicionales:
# - No se permiten producciones con RHS vacío: 'B ->' (error).
# - Para epsilon se debe usar explícitamente 'e' como alternativa.
# - Cada alternativa distinta de 'e' debe ser una cadena no vacía.
# - No se permite usar 'e' mezclada con otros símbolos (p.ej. 'ae' es inválido).
# ----------------------------------------------------------

from dataclasses import dataclass, field
from typing import List, Dict, Set

EPS = 'e'   # símbolo reservado para epsilon según el enunciado


@dataclass
class Grammar:
    start: str = 'S'
    nonterminals: Set[str] = field(default_factory=set)
    terminals: Set[str] = field(default_factory=set)
    productions: Dict[str, List[List[str]]] = field(default_factory=dict)

    @classmethod
    def from_lines(cls, lines: List[str]):
        """
        Parse lines of grammar input.

        Expected format of each production line:
            A -> alt1 alt2 alt3
        where:
          - A is a single uppercase letter (nonterminal),
          - alternatives are separated by spaces,
          - epsilon alternative must be exactly 'e'.
        """
        g = cls()

        for lineno, raw in enumerate(lines, start=1):
            raw = raw.strip()
            if not raw:
                continue

            if '->' not in raw:
                raise ValueError(f"[línea {lineno}] Producción inválida (falta '->'): {raw}")

            left, right = raw.split('->', 1)
            A = left.strip()

            # Validación del no terminal izquierdo
            if not A:
                raise ValueError(f"[línea {lineno}] Lado izquierdo vacío.")
            if not (A.isupper() and len(A) == 1):
                raise ValueError(f"[línea {lineno}] No terminal inválido '{A}'. Debe ser una única letra mayúscula.")

            g.nonterminals.add(A)

            # Validar RHS no vacío (no permitimos 'B ->' sin alternativas)
            if right.strip() == "":
                raise ValueError(f"[línea {lineno}] La producción para '{A}' tiene RHS vacío. Si desea epsilon, escriba 'e' explícitamente.")

            # alternativas separadas por espacios
            alternatives = right.strip().split()
            if not alternatives:
                raise ValueError(f"[línea {lineno}] No se encontraron alternativas para '{A}'.")

            prod_list = []

            for alt in alternatives:
                # alternativa no debe ser cadena vacía
                if alt == "":
                    raise ValueError(f"[línea {lineno}] Alternativa vacía en producción de '{A}'.")

                # Si la alternativa es exactamente EPS -> producción epsilon válida
                if alt == EPS:
                    prod = [EPS]
                else:
                    # no permitimos que 'e' aparezca mezclado con otros símbolos
                    if EPS in alt:
                        raise ValueError(f"[línea {lineno}] Uso inválido de '{EPS}' en alternativa '{alt}'. Si desea epsilon debe ser exactamente 'e'.")

                    # construimos la producción símbolo por símbolo
                    # (según especificación del proyecto cada símbolo puede ser un char;
                    #  aquí tratamos cada carácter como símbolo)
                    prod = list(alt)

                    # validamos que la alternativa no sea vacía después de procesar
                    if len(prod) == 0:
                        raise ValueError(f"[línea {lineno}] Alternativa vacía en producción de '{A}'.")

                # clasificar símbolos como terminales o no terminales
                for sym in prod:
                    if sym == EPS:
                        continue
                    if sym.isupper():
                        g.nonterminals.add(sym)
                    else:
                        g.terminals.add(sym)

                prod_list.append(prod)

            # añadir producciones para A
            if A in g.productions:
                g.productions[A].extend(prod_list)
            else:
                g.productions[A] = prod_list

        # limpieza de seguridad: elimino mayúsculas accidentalmente en terminals
        g.terminals = {t for t in g.terminals if not (t.isupper() or t == EPS or t == '$')}

        # verificación adicional: cada no terminal debe producir algo (requisito del enunciado)
        for NT in g.nonterminals:
            if NT not in g.productions or len(g.productions[NT]) == 0:
                raise ValueError(f"No terminal '{NT}' no tiene producciones asociadas.")

        return g

    def pretty(self) -> str:
        """
        Returns grammar in a human-readable form.
        """
        lines = []
        for A in sorted(self.productions.keys()):
            alts = []
            for prod in self.productions[A]:
                if prod == [EPS]:
                    alts.append(EPS)
                else:
                    alts.append("".join(prod))
            lines.append(f"{A} -> {' | '.join(alts)}")
        return "\n".join(lines)

    def debug_print(self):
        """
        Prints internal structure for debugging.
        """
        print("Start symbol:", self.start)
        print("Nonterminals:", sorted(self.nonterminals))
        print("Terminals:", sorted(self.terminals))
        print("Productions:")
        print(self.pretty())
