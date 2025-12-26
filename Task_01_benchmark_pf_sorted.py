import random
import timeit
from statistics import median

# ---------- Sorting algorithms ----------

def insertion_sort(lst):
    a = lst[:] 
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def merge(left, right):
    res = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    if i < len(left):
        res.extend(left[i:])
    if j < len(right):
        res.extend(right[j:])
    return res


def merge_sort(lst):
    a = lst[:]  

    def _ms(x):
        if len(x) <= 1:
            return x
        mid = len(x) // 2
        return merge(_ms(x[:mid]), _ms(x[mid:]))

    return _ms(a)


def timsort(lst):
    return sorted(lst)


# ---------- Data generators ----------

def gen_random(n, seed=42):
    rnd = random.Random(seed)
    return [rnd.randrange(0, n * 10) for _ in range(n)]

def gen_sorted(n):
    return list(range(n))

def gen_reversed(n):
    return list(range(n, 0, -1))

def gen_nearly_sorted(n, swaps_ratio=0.01, seed=42):
    a = list(range(n))
    rnd = random.Random(seed)
    k = max(1, int(n * swaps_ratio))
    for _ in range(k):
        i = rnd.randrange(n)
        j = rnd.randrange(n)
        a[i], a[j] = a[j], a[i]
    return a

def gen_few_unique(n, uniques=10, seed=42):
    rnd = random.Random(seed)
    return [rnd.randrange(0, uniques) for _ in range(n)]


# ---------- Benchmark helpers ----------

def time_one(func, data, repeat=5, number=1):
    t = timeit.repeat(lambda: func(data), repeat=repeat, number=number)
    return min(t) / number        # Найкращий запуск зазвичай наприйнятігий в бенчмарках


def run():
    algs = [
        ("Insertion", insertion_sort),
        ("Merge", merge_sort),
        ("Timsort(sorted)", timsort),
    ]

    datasets = [
        ("random", lambda n: gen_random(n, 42)),
        ("sorted", gen_sorted),
        ("reversed", gen_reversed),
        ("nearly_sorted(1%)", lambda n: gen_nearly_sorted(n, 0.01, 42)),
        ("few_unique(10)", lambda n: gen_few_unique(n, 10, 42)),
    ]

    sizes_small = [1000, 2000, 4000]
    sizes_big = [10000, 20000, 50000]  # Insertion може бути дуже повільним

    print("\n=== SMALL SIZES (ms) ===")
    print("dataset | n | Insertion | Merge | Timsort")
    print("-" * 55)
    for dname, dgen in datasets:
        for n in sizes_small:
            data = dgen(n)
            times = {}
            for aname, afunc in algs:
                times[aname] = time_one(afunc, data, repeat=5) * 1000
            print(f"{dname:18} | {n:5} | {times['Insertion']:9.3f} | {times['Merge']:6.3f} | {times['Timsort(sorted)']:7.3f}")

    print("\n=== BIG SIZES (ms): Merge vs Timsort ===")
    print("dataset | n | Merge | Timsort")
    print("-" * 45)
    for dname, dgen in [datasets[0], datasets[3]]:  # random + sorted
        for n in sizes_big:
            data = dgen(n)
            t_merge = time_one(merge_sort, data, repeat=3) * 1000
            t_tim = time_one(timsort, data, repeat=5) * 1000
            print(f"{dname:18} | {n:5} | {t_merge:6.3f} | {t_tim:7.3f}")


if __name__ == "__main__":      # перевірка
    x = gen_random(50, 1)
    assert insertion_sort(x) == sorted(x)
    assert merge_sort(x) == sorted(x)
    print("Sanity OK.")
    run()
