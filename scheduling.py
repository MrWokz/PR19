import time
import random
import heapq
from bellman_ford import bellman_ford

def dijkstra(num_vertices, edges, source):
    adj = {i: [] for i in range(num_vertices)}
    for u, v, w in edges:
        if w >= 0: adj[u].append((v, w))
    d = [float('inf')] * num_vertices
    d[source] = 0
    pq = [(0, source)]
    while pq:
        dist, u = heapq.heappop(pq)
        if dist > d[u]: continue
        for v, w in adj[u]:
            if d[u] + w < d[v]:
                d[v] = d[u] + w
                heapq.heappush(pq, (d[v], v))
    return d

print("=== ЧАСТИНА 2: ПЛАНУВАННЯ ЗАВДАНЬ ТА БЕНЧМАРКІНГ ===")
# Базовий граф (0=T1, 1=T2, 2=T3, 3=T4, 4=T5, 5=T6, 6=T7, 7=T8, 8=Source)
base_edges = [
    (8, 0, 0), (0, 1, -3), (0, 2, -3), (1, 3, -5),
    (2, 4, -4), (3, 5, -8), (4, 5, -6), (5, 6, -4), (6, 7, -5)
]
d, pred, cyc, _ = bellman_ford(9, base_edges, 8)
print(f"Критичний шлях закінчення проекту: {-d[7] + 2} днів")

print("\n--- Перевірка додаткових обмежень ---")
# Обмеження 1: T3 -> T5 з вагою -2. Обмеження 2: T4 має завершитися до T5 -> T5 -> T4 вага -2
constrained_edges = list(base_edges) + [(2, 4, -2), (4, 3, -2)]
_, _, cycle_detected, _ = bellman_ford(9, constrained_edges, 8)
print(f"Чи виявлено суперечність (від'ємний цикл): {cycle_detected}")

print("\n--- Порівняльний бенчмарк із Дейкстрою ---")
print(f"{'Кількість вершин':<20} | {'Bellman-Ford (с)':<20} | {'Dijkstra (с)':<20}")
print("-" * 66)
for size in [50, 100, 500]:
    test_edges = []
    for u in range(size):
        for _ in range(4):
            v = random.randint(0, size - 1)
            if u != v: test_edges.append((u, v, random.randint(1, 20)))
    t0 = time.perf_counter()
    bellman_ford(size, test_edges, 0)
    t_bf = time.perf_counter() - t0
    t0 = time.perf_counter()
    dijkstra(size, test_edges, 0)
    t_dj = time.perf_counter() - t0
    print(f"{size:<20} | {t_bf:<20.6f} | {t_dj:<20.6f}")
