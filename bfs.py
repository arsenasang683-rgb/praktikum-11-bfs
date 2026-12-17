
from custom_queue import LinkedQueue


def bfs(graph, start):
    visited = []
    queue = LinkedQueue()

    visited.append(start)
    queue.enqueue(start)

    while not queue.is_empty():
        vertex = queue.dequeue()

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.append(neighbor)
                queue.enqueue(neighbor)

    return visited


# Membuat graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}


# Menjalankan BFS
if __name__ == "__main__":
    print("Hasil Traversal BFS:")
    hasil = bfs(graph, 'A')
    print(*hasil)
