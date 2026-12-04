# Benchmark
# Measures the run time of the benchmark algorithm and proposed algorithm

from pathlib import Path
from time import perf_counter
import pandas as pd
from data import datasets
from main import find_seam, find_seam_recursive, calculate_energy, carve_one_seam, remove_seam


def test_data():
    test_cases = []
    for name, grid in datasets.items():
        height, width = len(grid), len(grid[0])
        test_cases.append((name, height * width, grid))
    return test_cases

def benchmark_algos(algo, test_cases, repeat = 5):
    times = []
    for name, pixel, grid in test_cases:
        for _ in range(repeat):
            start = perf_counter()
            algo(grid)
            end = perf_counter()
            times.append((name, pixel, end - start))
    return times

def run_benchmarks():
    test_cases = test_data()

    energy_times = benchmark_algos(calculate_energy, test_cases, repeat = 5)
    carve_times = benchmark_algos(carve_one_seam, test_cases, repeat = 5)

    energy_cases = [
        (name, pixel, calculate_energy(grid))
        for name, pixel, grid in test_cases
    ]
    proposed_times = benchmark_algos(find_seam, energy_cases, repeat = 5)

    base_times = benchmark_algos(find_seam_recursive, energy_cases, repeat = 5)

    seam_cases = [
        (name, pixel, (grid, find_seam(energy)[0]))
        for (name, pixel, grid), (_, _, energy) in zip(test_cases, energy_cases)
    ]

    remove_times = benchmark_algos(
        lambda case: remove_seam(case[0], case[1]), seam_cases, repeat = 5
    )
    
    df_energy = pd.DataFrame(energy_times, columns = ["Dataset", "Pixel", "Time"])
    df_energy["Algorithm"] = "calculated_energy"

    df_proposed = pd.DataFrame(proposed_times, columns = ["Dataset", "Pixel", "Time"])
    df_proposed["Algorithm"] = "Proposed"

    df_base = pd.DataFrame(base_times, columns = ["Dataset", "Pixel", "Time"])
    df_base["Algorithm"] = "Baseline"

    df_remove = pd.DataFrame(remove_times, columns = ["Dataset", "Pixel", "Time"])
    df_remove["Algorithm"] = "remove_seam"

    df_carve = pd.DataFrame(carve_times, columns = ["Dataset", "Pixel", "Time"])
    df_carve["Algorithm"] = "carve_one_seam"

    df_all = pd.concat(
        [df_energy, df_proposed, df_base, df_remove, df_carve], ignore_index = True
    )

    results_path = Path(__file__).resolve().parent.parent / "results" / "empirical_results.csv"
    df_all.to_csv(results_path, index = False)
    print("All Times: ")
    print(df_all)


if __name__ == '__main__':
    run_benchmarks()