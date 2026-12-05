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

We used Python's `unittest` framework to check seam selection, energy calculation, removal, and invalid inputs. Run the suite with `uv run python -m unittest discover -s Tests -p 'test.py'`. All eight tests passed.

The seam tests cover a single pixel, a single row, a single column, uniform energies with ties, diagonal paths, and paths along both image boundaries. They also compare the dynamic programming result with the recursive baseline on tied, boundary, diagonal, and competing-path cases. For a competing-path matrix, the test checks the expected minimum cost and verifies that consecutive seam columns differ by at most one.

Image-handling tests check grayscale and RGB energy calculations, including edge pixels, and verify that removing a seam preserves the remaining pixel order. An end-to-end example checks the carved image, selected seam, and cost, as well as confirming that the input image is unchanged. Invalid-input tests check empty and nonrectangular energy matrices, seams of the wrong length, disconnected or out-of-range seams, and removal from a one-column image.

These tests use small, in-memory arrays rather than image files. They do not assess visual quality on photographs or prove correctness for every possible input; comparisons with the recursive baseline are limited to selected small matrices.

## Benchmark method

The benchmark separates the main workflow into individual functions so that we can measure the performance of each part. We use two fixed test datasets, SMALL and MEDIUM, containing 9 and 25 pixels. For each dataset, the benchmark measures `calculate_energy`, the proposed dynamic programming `find_seam` algorithm, the recursive baseline `find_seam_recursive`, `remove_seam`, and the complete `carve_one_seam` workflow.

Each measurement is repeated 5 times using Python's `perf_counter()`, and the individual runtimes are saved to `results/empirical_results.csv`. Separating the functions allows us to compare the dynamic programming seam search directly with the recursive baseline without including energy calculation or seam removal in those measurements. Repeating the measurements also helps us observe normal run-to-run timing variation.

We limited the benchmark to the SMALL and MEDIUM datasets because the recursive baseline has exponential worst-case growth and becomes increasingly expensive as image height increases. `pandas` is used to organize and save the measurements to the CSV file. `perf_counter()` reports elapsed time in seconds, although many of our measurements are small enough to also be discussed in microseconds. The benchmark does not use an explicit timeout.

## Findings and limitations

The benchmark results support our expectation that the dynamic programming approach scales better than the recursive baseline. For the SMALL dataset with 9 pixels, the baseline averaged about 0.0000103 seconds while the proposed dynamic programming algorithm averaged about 0.0000064 seconds. This makes the baseline about 1.5 times slower on the smaller input. For the MEDIUM dataset with 25 pixels, the baseline averaged about 0.0000806 seconds while the proposed algorithm averaged about 0.0000160 seconds, making the baseline about 5 times slower. The larger difference on the MEDIUM dataset matches our theoretical analysis because the baseline explores many possible seams recursively, while the dynamic programming approach stores the best result for each pixel instead of repeatedly solving the same subproblems.

The results also have some limitations. We only benchmarked two small datasets, so the experiment does not fully show how quickly the performance difference would grow on larger images. The recursive baseline becomes expensive as the image height increases, which limits the sizes that can reasonably be compared. There is also some timing variation on the SMALL dataset because both algorithms finish in only a few microseconds, so normal timing and system overhead can have a noticeable effect. Our tests show that the baseline and dynamic programming methods agree on the minimum seam for the tested energy matrices, including boundary cases, ties, and competing paths. However, finding a minimum-energy seam only optimizes the energy rule being used. Removing a low-energy seam may still distort an important structure in an actual image, and high-contrast sensor static could receive a high energy value and remain in the image rather than being removed.

![Baseline and proposed algorithm benchmark](results/benchmark_plot.png)
