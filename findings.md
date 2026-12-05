# Deliverable 3: Findings and Reflection

**Team:** Lynsey Arthur, Abishek Dhakal, Jayden Wilson, Sam

## Problem Description

Our project explores seam carving as a way to reduce the width of an image while trying to preserve visually important information. The original project involved repeatedly removing vertical seams from an image, but our final implementation focuses on finding and removing one minimum-energy vertical seam. This gave us a smaller version of the same optimization problem that allowed us to directly compare our two algorithms.

An image is represented as a grid with $m$ rows and $n$ columns. Each pixel receives an energy value based on the differences between its horizontal and vertical neighbors. Higher energy represents greater contrast or visual change. A valid vertical seam contains exactly one pixel from every row, and the column can move down-left, straight down, or down-right between consecutive rows.

The goal is to find a valid seam with the minimum total energy, where the total energy is the sum of the energy values of all pixels in the seam. After finding the seam, those pixels are removed while preserving the order of the remaining pixels in every row. This reduces the width of the image by one column.

## Theoretical Expectations

We compared two algorithms for finding a minimum-energy vertical seam: a recursive brute-force baseline and a bottom-up dynamic programming approach.

The recursive baseline starts from every possible pixel in the top row and explores every valid seam by recursively trying the possible moves into the next row. Since each step can have up to three choices, the number of possible seams grows exponentially with the height of the image. For an image with $m$ rows and $n$ columns, our implementation has a worst-case running time bounded by:

$$
O(nm3^{m-1})
$$

The proposed dynamic programming algorithm avoids repeatedly exploring the same subproblems. For each pixel, it stores the minimum total energy needed to reach that pixel from the top row. Each pixel only needs to consider up to three possible predecessors from the previous row. Finding the minimum-energy seam therefore takes:

$$
O(mn)
$$

Based on these theoretical bounds, we expected the two algorithms to have relatively similar runtimes on very small inputs, but we expected the difference to become larger as the image size increased. The recursive baseline should become increasingly expensive because of the number of possible seams it explores, while the dynamic programming algorithm should scale more efficiently by storing and reusing previously calculated results.

## Empirical Synthesis

We evaluated the algorithms using two fixed datasets. The SMALL dataset is a $3 \times 3$ grid containing 9 pixels, and the MEDIUM dataset is a $5 \times 5$ grid containing 25 pixels. Each algorithm was measured five times using Python's `perf_counter()` timer.

The benchmark measured the recursive baseline and dynamic programming seam search separately so that we could directly compare the two approaches. It also measured energy calculation, seam removal, and the complete one-seam carving workflow separately.

![Baseline and dynamic programming benchmark](results/benchmark_plot.png)

The empirical results support our theoretical expectation that the dynamic programming approach scales better than the recursive baseline. On the SMALL dataset, both algorithms completed extremely quickly and their runtimes were relatively close. On the MEDIUM dataset, the difference became much more noticeable.

Using the median measurements shown in our final benchmark analysis, the baseline took about 80.3 microseconds on the $5 \times 5$ grid while the dynamic programming search took about 15.5 microseconds. This made the dynamic programming search approximately 5.2 times faster on that input.

When increasing the input from the $3 \times 3$ grid to the $5 \times 5$ grid, the baseline runtime grew by about 9.9 times while the dynamic programming runtime grew by about 2.5 times. This does not prove the theoretical complexity by itself, but the observed pattern agrees with our analysis that the recursive baseline grows much more quickly than the $O(mn)$ dynamic programming approach.

The logarithmic benchmark view also makes it easier to compare operations whose runtimes are very small:

![Log-scale benchmark comparison](results/benchmark_plot_log.png)

## Baseline Comparison

The recursive baseline is useful because it provides a simple reference solution. It explicitly explores every valid vertical seam, calculates the total energy of each complete path, and keeps a minimum-energy result. This makes it useful for checking whether the dynamic programming algorithm returns the same optimal result on small inputs.

The main disadvantage of the baseline is the repeated work. Different recursive paths repeatedly solve similar smaller problems, and the number of possible paths increases rapidly with image height. The dynamic programming algorithm avoids this by storing the minimum cost of reaching each pixel and using those stored results when processing the following row.

Our automated tests compare the recursive baseline and dynamic programming solution on several energy grids. The algorithms agree on the tested minimum-energy seams, including cases involving ties, image boundaries, diagonal seams, and competing paths. The dynamic programming approach therefore maintained the expected results in our tests while becoming considerably faster than the baseline on the larger benchmark input.

## Discrepancies and Limitations

The empirical results are not perfectly smooth, especially on the SMALL dataset. Both algorithms complete in only a few microseconds for these inputs, so timer overhead, operating-system scheduling, and other normal system activity can noticeably affect individual measurements. Running each benchmark five times helps us see the overall pattern instead of depending on one measurement.

The largest limitation of the benchmark is the small number of input sizes. We only tested $3 \times 3$ and $5 \times 5$ fixed grids. The recursive baseline becomes increasingly expensive as image height increases, but two small datasets are not enough to make strong empirical claims about performance on full-size images.

Another limitation is that our evaluation focuses on the numerical energy matrices and algorithmic behavior rather than the perceived quality of real images. A minimum-energy seam is optimal according to the energy rule being used, but low energy does not guarantee that a pixel is visually unimportant to a person. In the original deep-space probe scenario, high-contrast sensor static could also receive a high energy value and remain in the image rather than being selected for removal.

## Reflection

### Design Process and Structural Changes

One of the biggest changes during the project was simplifying the scope. The original problem involved repeatedly finding and removing seams until an image reached a desired width. Our final implementation instead focuses on finding and removing one minimum-energy vertical seam.

This change allowed us to focus directly on the main algorithmic problem and make a fair comparison between the recursive baseline and dynamic programming approach. It also avoided adding repeated energy recalculation and multiple seam removals before we had verified that the basic seam-finding algorithms worked correctly.

Our baseline gave us an important reference point during development. Because the recursive algorithm explores every valid seam, we could compare its answer against the dynamic programming result on small energy grids. This helped separate correctness from performance: first we could check whether both approaches found the same minimum result, and then we could compare how much work each approach required.

### Testing and Debugging

Testing was important because there are several cases where seam carving can behave differently than a simple path through the middle of an image. Our tests include single-row and single-column inputs, uniform energy values and ties, diagonal seams, left and right boundaries, competing paths, grayscale and RGB energy calculations, seam removal, the complete one-seam workflow, and invalid inputs.

One important design detail was making the tie behavior consistent between the two algorithms. When multiple seams have the same minimum energy, both implementations use the same leftmost tie rule. This allowed us to compare the actual seams instead of only comparing their total energy.

The benchmarking process also showed us that very small runtimes can be difficult to interpret. On tiny grids, normal measurement variation can be a meaningful portion of the entire runtime. Looking at repeated measurements and comparing the change between the SMALL and MEDIUM inputs gave us a more useful picture than relying on one timing result.

### Improvements From Earlier Deliverables

The first major improvement from our earlier planning was the scope change from repeated seam removal to one seam. This made the implementation more manageable while still preserving the main recursive-versus-dynamic-programming comparison.

The second improvement was turning the theoretical algorithms into implementations that use the same energy matrix and tie-breaking rule. This gave us a direct correctness comparison between the baseline and proposed solution.

We also expanded the project beyond the basic seam search by testing grayscale and RGB energy calculations, validating seam removal, handling invalid inputs, and benchmarking the individual parts of the workflow. The benchmark records multiple trials rather than relying on one measurement and provides visualizations that make the performance difference easier to see.

## Conclusion

Our results support the main theoretical expectation of the project. The recursive baseline provides a useful and understandable reference solution, but the number of paths it explores grows rapidly with image height. The bottom-up dynamic programming approach avoids much of this repeated work by storing the best result for each pixel, giving it an $O(mn)$ seam-search running time.

The performance difference was already noticeable on the $5 \times 5$ benchmark, where dynamic programming was about 5.2 times faster than the recursive baseline using the median measurements. At the same time, our limited input sizes mean that the empirical results should be treated as initial evidence rather than a complete large-scale performance study.

Future work could benchmark more input sizes, test larger and real images, evaluate the visual quality of removed seams, and extend the implementation from removing one seam to repeatedly removing seams while recalculating energy after each removal.
