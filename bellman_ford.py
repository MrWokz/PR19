def bellman_ford(num_vertices, edges, source):
    d = [float('inf')] * num_vertices
    pred = [-1] * num_vertices
    d[source] = 0
    
    history = []
    history.append(list(d))
    
    for it in range(num_vertices - 1):
        updated = False
        for src, dst, weight in edges:
            if d[src] != float('inf') and d[src] + weight < d[dst]:
                d[dst] = d[src] + weight
                pred[dst] = src
                updated = True
        history.append(list(d))
        if not updated:
            while len(history) < num_vertices:
                history.append(list(d))
            return d, pred, False, history
            
    has_negative_cycle = False
    for src, dst, weight in edges:
        if d[src] != float('inf') and d[src] + weight < d[dst]:
            has_negative_cycle = True
            break
            
    return d, pred, has_negative_cycle, history

def reconstruct_path(pred, source, target):
    if pred[target] == -1 and target != source:
        return []
    path = []
    curr = target
    while curr != -1:
        path.append(curr)
        if curr == source:
            break
        curr = pred[curr]
    path.reverse()
    return path
