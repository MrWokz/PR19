import unittest
from bellman_ford import bellman_ford

class TestBellmanFord(unittest.TestCase):
    def test_no_negative_edges(self):
        edges = [(0, 1, 4), (0, 2, 2), (1, 2, 3), (2, 3, 2), (1, 3, 2)]
        d, _, cyc, _ = bellman_ford(4, edges, 0)
        self.assertFalse(cyc)
        self.assertEqual(d, [0, 4, 2, 4])

    def test_negative_edges_no_cycle(self):
        edges = [(0, 1, 6), (0, 2, 7), (1, 4, -4), (2, 3, -3), (3, 1, -2)]
        d, _, cyc, _ = bellman_ford(5, edges, 0)
        self.assertFalse(cyc)
        self.assertEqual(d[4], -2)

    def test_negative_cycle(self):
        edges = [(0, 1, 1), (1, 2, -1), (2, 3, -1), (3, 1, -1)]
        _, _, cyc, _ = bellman_ford(4, edges, 0)
        self.assertTrue(cyc)

    def test_unreachable_vertices(self):
        edges = [(0, 1, 2), (2, 3, 1)]
        d, _, _, _ = bellman_ford(4, edges, 0)
        self.assertEqual(d[2], float('inf'))

    def test_single_vertex(self):
        edges = []
        d, _, cyc, _ = bellman_ford(1, edges, 0)
        self.assertFalse(cyc)
        self.assertEqual(d, [0])

    def test_early_stopping(self):
        edges = [(0, 1, 2), (1, 2, 3)]
        d, _, cyc, hist = bellman_ford(3, edges, 0)
        self.assertFalse(cyc)
        self.assertEqual(d, [0, 2, 5])

if __name__ == '__main__':
    unittest.main()
