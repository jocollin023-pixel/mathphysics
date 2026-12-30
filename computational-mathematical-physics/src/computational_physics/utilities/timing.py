"""Small wall-clock timing helper."""

from time import perf_counter


def best_time(func, repeats=3):
    """Shortest wall-clock time in seconds over several calls of func()."""
    times = []
    for _ in range(repeats):
        start = perf_counter()
        func()
        times.append(perf_counter() - start)
    return min(times)
