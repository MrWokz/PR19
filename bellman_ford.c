#include "bellman_ford.h"
#include <stdio.h>
#include <stdlib.h>
#define INF 1000000

void run_bellman_ford(int num_vertices, int num_edges, Edge* edges, int source, int target) {
    int* d = (int*)malloc(num_vertices * sizeof(int));
    int* pred = (int*)malloc(num_vertices * sizeof(int));
    for (int i = 0; i < num_vertices; i++) { d[i] = INF; pred[i] = -1; }
    d[source] = 0;
    
    for (int it = 0; it < num_vertices - 1; it++) {
        int updated = 0;
        for (int j = 0; j < num_edges; j++) {
            int u = edges[j].src; int v = edges[j].dst; int w = edges[j].weight;
            if (d[u] != INF && d[u] + w < d[v]) { d[v] = d[u] + w; pred[v] = u; updated = 1; }
        }
        printf("Ітерація %d d[]: ", it + 1);
        for (int i = 0; i < num_vertices; i++) {
            if (d[i] == INF) printf("inf "); else printf("%d ", d[i]);
        }
        printf("\n");
        if (!updated) { printf("Рання зупинка активована.\n"); break; }
    }
    int has_neg = 0;
    for (int j = 0; j < num_edges; j++) {
        int u = edges[j].src; int v = edges[j].dst; int w = edges[j].weight;
        if (d[u] != INF && d[u] + w < d[v]) { has_neg = 1; break; }
    }
    if (has_neg) { printf("[УВАГА] Виявлено від'ємний цикл!\n"); }
    else {
        printf("\nШлях до вершини %d: ", target);
        int curr = target;
        while(curr != -1) { printf("%d <- ", curr); curr = pred[curr]; }
        printf("Start\n");
    }
    free(d); free(pred);
}
