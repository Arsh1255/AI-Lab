# AI Lab

**Abdul Khadar D Jamadar**  
USN: **1BM24CS005** | Semester V | Section **5F**  
Faculty: **Prof. Pooja Ahuja**  
B.M.S. College of Engineering - Artificial Intelligence Laboratory

Eleven programs are organized into ten weekly folders. Week 1 contains
Tic-Tac-Toe and the vacuum cleaner agent. Week 2 includes DFS and IDDFS
together for the 8-puzzle, matching the lab template's grouping.

## Contents

| Program | Week | Topic | Python | Output |
|---|---|---|---|---|
| 1 | 01 | Tic-Tac-Toe using Minimax | [Code](week_01/tic_tac_toe.py) | [PNG](week_01/tic_tac_toe_output.png) |
| 2 | 01 | Simple Reflex Vacuum Cleaner Agent | [Code](week_01/vacuum_cleaner.py) | [PNG](week_01/vacuum_cleaner_output.png) |
| 3 | 02 | 8-Puzzle using DFS and Iterative Deepening | [Code](week_02/puzzle_dfs_iddfs.py) | [PNG](week_02/puzzle_dfs_iddfs_output.png) |
| 4 | 03 | A* Search for the 8-Puzzle | [Code](week_03/astar_puzzle.py) | [PNG](week_03/astar_puzzle_output.png) |
| 5 | 04 | N-Queens using Hill Climbing | [Code](week_04/hill_climbing.py) | [PNG](week_04/hill_climbing_output.png) |
| 6 | 05 | 8-Queens using Simulated Annealing | [Code](week_05/simulated_annealing.py) | [PNG](week_05/simulated_annealing_output.png) |
| 7 | 06 | Propositional Logic: Truth-Table Entailment | [Code](week_06/propositional_logic.py) | [PNG](week_06/propositional_logic_output.png) |
| 8 | 07 | Unification in First-Order Logic | [Code](week_07/unification.py) | [PNG](week_07/unification_output.png) |
| 9 | 08 | First-Order Logic using Forward Reasoning | [Code](week_08/forward_reasoning.py) | [PNG](week_08/forward_reasoning_output.png) |
| 10 | 09 | First-Order Logic using Resolution | [Code](week_09/fol_resolution.py) | [PNG](week_09/fol_resolution_output.png) |
| 11 | 10 | Alpha-Beta Pruning | [Code](week_10/alpha_beta.py) | [PNG](week_10/alpha_beta_output.png) |

## Run

Python 3.10 or later; the lab programs use only the standard library.

```console
python week_01/tic_tac_toe.py
python week_01/tic_tac_toe.py --play
python week_02/puzzle_dfs_iddfs.py
```

Run any other script in the same way. Each script runs independently.
Every `.txt` file is captured stdout from the corresponding program.
Every `_output.png` is a terminal-style rendering of that exact output,
using the requested display prompt `C:\User\Arsh\AI>` and USN.
These images are generated terminal renderings, rather than desktop captures.
The displayed prompt is a presentation setting, not execution-location evidence.
The annealing demo uses a fixed seed so its output is reproducible.

## Lab record

[Download the PDF record](report/AI_Lab_Record_1BM24CS005.pdf).
The cover and certificate preserve the supplied template's layout and logos.
Its old handwritten pages have been replaced by the student's supplied pages,
matched by content, cropped and rotated upright. Source code is selectable
monospace text. All 11 experiments include an output image.

The A* notes describe the general algorithm; its runnable example uses the
same two-move board as the DFS/IDDFS demonstration. Propositional entailment
uses the scanned Week 6 formulas, forward reasoning uses Robert, and resolution
uses the scanned John/Anil/peanuts knowledge base rather than the template's
different example. The resolution demo uses function-free first-order clauses
and unifies variables after standardizing clauses apart; its search budget
reports an unknown result by raising an error if exhausted.

## Validation and timeline

Run the included checks: `python validation/verify_programs.py`.

All 11 scripts were executed, and 150 validation checks passed on Python 3.14.7.
The checks include every legal human response against the Minimax strategy,
all two-room vacuum configurations, puzzle transitions and unsolvability,
queen conflicts, entailment counterexamples, unification failure cases,
inference proofs, and alpha-beta comparison against exhaustive Minimax.

This repository was assembled on 2026-12-08. The weekly commit dates are a
reconstructed organizational timeline spanning September-December 2026,
requested by the owner; they do not establish original completion, attendance,
submission, or execution dates.
