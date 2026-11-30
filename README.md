# Deliverable 2: Seam Carving Implementation and Evaluation

We decided to use the simplified approach: find and remove one vertical seam rather than repeatedly removing multiple seams. A seam contains one pixel per row, and consecutive columns differ by at most one.

The project compares a recursive baseline that enumerates all valid seams with a bottom-up dynamic programming algorithm. Both methods use the same pixel energy values and tie rule to find a minimum-energy seam.
