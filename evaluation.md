# Deliverable 2: Implementation and Evaluation

**Team:** Lynsey Arthur, Abishek Dhakal, Jayden Wilson, Sam  
**Date:** November 19th, 2026  

## Problem and approach

Given an image with $m$ rows and $n$ columns, find a single minimum-energy vertical seam to remove. A seam contains one pixel in every row, and the column positions in consecutive rows differ by at most one. Pixel energy measures visual importance using the differences between horizontal and vertical neighbors. For RGB pixels, the differences across all three color channels are added. At image edges, the pixel itself replaces a missing neighbor. The cost of a seam is the sum of its pixels' energies.

- **Baseline:** Recursively enumerate all valid vertical seams, calculate each seam's total energy, and retain a minimum-energy seam.
- **Dynamic programming:** Let $M[i][j]$ be the minimum total energy of a seam through rows $0$ to $i$ that ends at pixel $(i,j)$. Initialize $M[0][j] = E[0][j]$. For each remaining row, compute

  $$M[i][j] = E[i][j] + \min_{p \in \{j-1,j,j+1\},\;0 \le p < n} M[i-1][p].$$

  The minimum entry in the last row gives the cost of an optimal seam. Follow the chosen predecessor for each pixel upward to recover the seam. This finds a minimum-energy seam because every valid seam ending at $(i,j)$ must come from one of those valid predecessor pixels.

## Implementation

The implementation stores pixel energies and cumulative costs in two-dimensional arrays and records the selected predecessor column for each entry. It fills the cost matrix from top to bottom, selects a minimum in the last row, and backtracks to produce one column index per row. It then removes those pixels while preserving the order of the remaining pixels in each row. The baseline and dynamic programming method use the same energy values and tie rule: choose the leftmost bottom pixel, then the leftmost predecessor at each step.

Computing the energy matrix and filling the dynamic programming table each take $O(mn)$ time, assuming constant time per pixel; backtracking takes $O(m)$ time. The cost and predecessor tables each have $m$ rows and $n$ columns. Removing the seam and constructing the output also takes $O(mn)$ time and requires space for an $m$ by $(n-1)$ output image. The recursive baseline has exponential worst-case running time, bounded by $O(nm3^{m-1})$, and keeps track of the current seam as it explores each possibility. These bounds describe the implementation in `src/main.py`.

## Testing

[TODO: add meaningful cases, image handling checks, and any known limitations.]

## Benchmark method

[TODO: describe the benchmark script, input generation, and measured data. Include hardware and software environment, number of repetitions, and any timeouts or limits.]

## Findings and limitations

[TODO: summarize the observed scaling and comparison using the measured data. Explain any timeouts, variation, and limits of the experiment. Include a visual observation of the output if tested; low-energy removal may still distort important structures or retain high-contrast static.]
