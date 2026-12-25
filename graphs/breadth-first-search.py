from collections import deque, defaultdict

def BFS(graph, start):
    visited = set()
    queue = deque()
    
    visited.add(start)
    queue.append(start)
    print("\nBFS Traversal:")

    while queue:
        vertex = queue.popleft()
        print(vertex, end=" ")
        
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

graph = defaultdict(list)

edges = int(input("Enter number of edges: "))
print("Enter edges (e.g., A B):")
for _ in range(edges):
    u, v = input().split()
    graph[u].append(v)
    graph[v].append(u)  # Remove this line if your graph is directed

start_node = input("Enter starting node: ")

if start_node in graph:
    BFS(graph, start_node)
else:
    print("Starting node not found in the graph.")
