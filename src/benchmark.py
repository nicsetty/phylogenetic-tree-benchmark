import time
import tracemalloc


def benchmark_algorithm(algorithm_fn, matrix, *args):
    tracemalloc.start()
    start_time = time.perf_counter()

    result = algorithm_fn(matrix, *args)

    end_time = time.perf_counter()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    runtime = end_time - start_time
    peak_kb = peak / 1024

    return result, runtime, peak_kb
