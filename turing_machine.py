"""
Minimalist Turing Machine simulator.
Inspired by Modelos de Computación (UGR, Tema 7) & Stanford Automata Theory.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from typing import Dict, Iterable, List, Tuple

BLANK = "_"
TransitionKey = Tuple[str, str]  # (state, read_symbol)
TransitionVal = Tuple[str, str, str]  # (next_state, write_symbol, direction L|R|S)


@dataclass(frozen=True)
class TuringMachine:
    name: str
    description: str
    transitions: Dict[TransitionKey, TransitionVal]
    start_state: str
    accept_states: frozenset[str]
    reject_states: frozenset[str] = frozenset({"q_reject"})
    blank: str = BLANK

    def run(
        self, input_str: str, max_steps: int = 500
    ) -> Tuple[bool, List[str], str]:
        """Execute the Turing Machine on input_str.

        Returns (accepted, trace_lines, final_tape).
        """
        tape: Dict[int, str] = {i: ch for i, ch in enumerate(input_str)}
        head = 0
        state = self.start_state
        trace: List[str] = [self._format_snapshot(tape, head, state, 0)]

        for step in range(1, max_steps + 1):
            if state in self.accept_states:
                return True, trace, self._render_tape(tape)
            if state in self.reject_states:
                return False, trace, self._render_tape(tape)

            symbol = tape.get(head, self.blank)
            action = self.transitions.get((state, symbol))
            if action is None:
                trace.append(f"  [halt] no transition for ({state}, '{symbol}')")
                return False, trace, self._render_tape(tape)

            next_state, write_sym, move = action
            tape[head] = write_sym
            if move == "R":
                head += 1
            elif move == "L":
                head -= 1
            elif move != "S":
                raise ValueError(f"Invalid move direction: {move}")

            state = next_state
            trace.append(self._format_snapshot(tape, head, state, step))

            if state in self.accept_states:
                return True, trace, self._render_tape(tape)
            if state in self.reject_states:
                return False, trace, self._render_tape(tape)

        trace.append(f"  [halt] exceeded max_steps={max_steps}")
        return False, trace, self._render_tape(tape)

    def _render_tape(self, tape: Dict[int, str]) -> str:
        if not tape:
            return ""
        min_i = min(tape)
        max_i = max(tape)
        raw = "".join(tape.get(i, self.blank) for i in range(min_i, max_i + 1))
        return raw.strip(self.blank)

    def _format_snapshot(
        self, tape: Dict[int, str], head: int, state: str, step: int
    ) -> str:
        indices = list(tape.keys()) + [head]
        min_i, max_i = min(indices), max(indices)
        cells = []
        for i in range(min_i, max_i + 1):
            ch = tape.get(i, self.blank)
            cells.append(f"[{ch}]" if i == head else f" {ch} ")
        return f"{step:03d} | {state:<10} | {''.join(cells)}"


def build_0n1n2n_machine() -> TuringMachine:
    """Recognizes L = {0^n 1^n 2^n | n >= 1} (Chomsky Type 0 / Context-Sensitive).
    Neither a DFA nor a PDA can recognize this language.
    """
    t: Dict[TransitionKey, TransitionVal] = {
        # q0: find an unmarked '0' and mark it 'X'
        ("q0", "0"): ("q1", "X", "R"),
        ("q0", "Y"): ("q4", "Y", "R"),
        # q1: skip '0's and 'Y's to find first unmarked '1'
        ("q1", "0"): ("q1", "0", "R"),
        ("q1", "Y"): ("q1", "Y", "R"),
        ("q1", "1"): ("q2", "Y", "R"),
        # q2: skip '1's and 'Z's to find first unmarked '2'
        ("q2", "1"): ("q2", "1", "R"),
        ("q2", "Z"): ("q2", "Z", "R"),
        ("q2", "2"): ("q3", "Z", "L"),
        # q3: rewind left back to 'X'
        ("q3", "0"): ("q3", "0", "L"),
        ("q3", "1"): ("q3", "1", "L"),
        ("q3", "Y"): ("q3", "Y", "L"),
        ("q3", "Z"): ("q3", "Z", "L"),
        ("q3", "X"): ("q0", "X", "R"),
        # q4: verify only Ys and Zs remain before blank
        ("q4", "Y"): ("q4", "Y", "R"),
        ("q4", "Z"): ("q4", "Z", "R"),
        ("q4", BLANK): ("q_accept", BLANK, "S"),
    }
    return TuringMachine(
        name="0n1n2n",
        description="Recognizes {0^n 1^n 2^n | n >= 1} — impossible for DFA or PDA.",
        transitions=t,
        start_state="q0",
        accept_states=frozenset({"q_accept"}),
    )


def build_binary_increment_machine() -> TuringMachine:
    """Increments a non-empty binary number by 1."""
    t: Dict[TransitionKey, TransitionVal] = {
        ("q_right", "0"): ("q_right", "0", "R"),
        ("q_right", "1"): ("q_right", "1", "R"),
        ("q_right", BLANK): ("q_add", BLANK, "L"),
        ("q_add", "0"): ("q_accept", "1", "S"),
        ("q_add", "1"): ("q_add", "0", "L"),
        ("q_add", BLANK): ("q_accept", "1", "S"),
    }
    return TuringMachine(
        name="binary_increment",
        description="Adds 1 to a binary number on the tape.",
        transitions=t,
        start_state="q_right",
        accept_states=frozenset({"q_accept"}),
    )


def build_palindrome_machine() -> TuringMachine:
    """Recognizes binary palindromes over {0, 1}*."""
    t: Dict[TransitionKey, TransitionVal] = {
        ("q0", BLANK): ("q_accept", BLANK, "S"),
        ("q0", "0"): ("q_find_0", BLANK, "R"),
        ("q0", "1"): ("q_find_1", BLANK, "R"),
        ("q_find_0", "0"): ("q_find_0", "0", "R"),
        ("q_find_0", "1"): ("q_find_0", "1", "R"),
        ("q_find_0", BLANK): ("q_check_0", BLANK, "L"),
        ("q_find_1", "0"): ("q_find_1", "0", "R"),
        ("q_find_1", "1"): ("q_find_1", "1", "R"),
        ("q_find_1", BLANK): ("q_check_1", BLANK, "L"),
        ("q_check_0", BLANK): ("q_accept", BLANK, "S"),
        ("q_check_0", "0"): ("q_rewind", BLANK, "L"),
        ("q_check_1", BLANK): ("q_accept", BLANK, "S"),
        ("q_check_1", "1"): ("q_rewind", BLANK, "L"),
        ("q_rewind", "0"): ("q_rewind", "0", "L"),
        ("q_rewind", "1"): ("q_rewind", "1", "L"),
        ("q_rewind", BLANK): ("q0", BLANK, "R"),
    }
    return TuringMachine(
        name="palindrome",
        description="Accepts binary palindromes over {0, 1}*.",
        transitions=t,
        start_state="q0",
        accept_states=frozenset({"q_accept"}),
    )


MACHINES = {
    "0n1n2n": build_0n1n2n_machine,
    "binary_increment": build_binary_increment_machine,
    "palindrome": build_palindrome_machine,
}


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Minimalist Turing Machine simulator (Modelos de Computación)."
    )
    parser.add_argument(
        "--machine",
        choices=sorted(MACHINES),
        default="0n1n2n",
        help="Which built-in Turing Machine to run.",
    )
    parser.add_argument(
        "--tape",
        default="001122",
        help="Initial input string on the tape.",
    )
    parser.add_argument(
        "--max-steps",
        type=int,
        default=500,
        help="Maximum execution steps before halting.",
    )
    args = parser.parse_args(list(argv) if argv is not None else None)

    tm = MACHINES[args.machine]()
    accepted, trace, final_tape = tm.run(args.tape, max_steps=args.max_steps)

    print(f"Machine : {tm.name} — {tm.description}")
    print(f"Input   : {args.tape!r}")
    print("-" * 52)
    for line in trace:
        print(line)
    print("-" * 52)
    print(f"Result  : {'ACCEPT' if accepted else 'REJECT'}")
    print(f"Tape    : {final_tape!r}")
    return 0 if accepted else 1


if __name__ == "__main__":
    raise SystemExit(main())
