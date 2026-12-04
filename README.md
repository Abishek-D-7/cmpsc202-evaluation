# Deliverable 2: Seam Carving Implementation and Evaluation

We decided to use the simplified approach: find and remove one vertical seam rather than repeatedly removing multiple seams. A seam contains one pixel per row, and consecutive columns differ by at most one.

The project compares a recursive baseline that enumerates all valid seams with a bottom-up dynamic programming algorithm. Both methods use the same pixel energy values and tie rule to find a minimum-energy seam.

## Project files

- `src/`: seam-carving implementation, benchmark script, and input data.
- `tests/`: unit tests. Run them from the project root with `python -m unittest discover -s tests -p 'test.py'`.
- `results/`: benchmark data, plots, and the plotting notebook. Run the notebook with `results/` as its working directory.
- `evaluation.md`: implementation, testing, and evaluation report.

Run the benchmark from the project root with `python src/benchmark.py` after installing the project dependencies. It writes `results/empirical_results.csv`.
