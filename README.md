# The Turing Trap

> *Started out of curiosity after taking **Modelos de Computación** (UGR, 2026/27) — bridging Alan Turing's 1936 tape with Stanford HAI's [The Turing Trap](https://digitaleconomy.stanford.edu/publications/the-turing-trap/).*

## What is this?

In *Modelos de Computación* (Tema 7), you see why models of computation form a hierarchy:
- **DFA (Regular):** finite memory — cannot recognize $0^n 1^n$.
- **PDA (Context-Free):** one stack — recognizes $0^n 1^n$, but fails on $0^n 1^n 2^n$.
- **Turing Machine:** unbounded tape + read/write head — recognizes $0^n 1^n 2^n$ and captures universal computation.

In 1950, Turing proposed the *Imitation Game*. Seven decades later, Stanford's Erik Brynjolfsson warned about **The Turing Trap**: when we build AI merely to *imitate* humans (substitution) rather than *augment* them (complementarity), we automate away leverage instead of expanding what humans + machines can compute together.

This tiny repo puts both side by side:
1. **`turing_machine.py`** — Zero-dependency Python Turing Machine simulator with `0n1n2n`, `binary_increment`, and `palindrome`.
2. **`index.html`** — Minimalist interactive sandbox (tape visualizer + Turing Trap explorer) you can open directly in any browser.

## Quickstart

```bash
# Run the classic 0^n 1^n 2^n machine from Tema 7
python turing_machine.py --machine 0n1n2n --tape 001122

# Run unit tests
python -m unittest test_turing_machine.py
```

Or just open `index.html` in your browser.
