
import unittest
from custom_queue import LinkedQueue
from bfs import bfs


class TestLinkedQueue(unittest.TestCase):

    def test_enqueue(self):
        queue = LinkedQueue()
        queue.enqueue("A")
        queue.enqueue("B")
        self.assertEqual(queue.size(), 2)

    def test_dequeue(self):
        queue = LinkedQueue()
        queue.enqueue("A")
        queue.enqueue("B")
        self.assertEqual(queue.dequeue(), "A")
        self.assertEqual(queue.size(), 1)

    def test_peek(self):
        queue = LinkedQueue()
        queue.enqueue("A")
        self.assertEqual(queue.peek(), "A")

    def test_is_empty(self):
        queue = LinkedQueue()
        self.assertTrue(queue.is_empty())
        queue.enqueue("A")
        self.assertFalse(queue.is_empty())


class TestBFS(unittest.TestCase):

    def test_bfs_traversal(self):
        graph = {
            'A': ['B', 'C'],
            'B': ['D', 'E'],
            'C': ['F'],
            'D': [],
            'E': [],
            'F': []
        }

        hasil = bfs(graph, 'A')

        self.assertEqual(
            hasil,
            ['A', 'B', 'C', 'D', 'E', 'F']
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
