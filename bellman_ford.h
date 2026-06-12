#ifndef BELLMAN_FORD_H
#define BELLMAN_FORD_H
typedef struct { int src, dst, weight; } Edge;
void run_bellman_ford(int num_vertices, int num_edges, Edge* edges, int source, int target);
#endif
