class QueueNode:
    """Simpul internal untuk antrean BFS."""

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedQueue:
    """Implementasi ADT Queue berbasis Linked List."""

    def __init__(self):
        self._front = None
        self._rear = None
        self._size = 0

    def is_empty(self):
        return self._front is None

    def enqueue(self, data):
        new_node = QueueNode(data)

        if self.is_empty():
            self._front = new_node
        else:
            self._rear.next = new_node

        self._rear = new_node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue kosong")

        data = self._front.data
        self._front = self._front.next

        if self._front is None:
            self._rear = None

        self._size -= 1
        return data

    def peek(self):
        if self.is_empty():
            raise IndexError("Queue kosong")

        return self._front.data

    def size(self):
        return self._size

    def __len__(self):
        return self._size

    def __str__(self):
        elements = []
        current = self._front

        while current is not None:
            elements.append(str(current.data))
            current = current.next

        return "Front -> " + " -> ".join(elements) + " -> None"


if __name__ == "__main__":
    queue = LinkedQueue()

    queue.enqueue("A")
    queue.enqueue("B")
    queue.enqueue("C")

    print("Isi Queue:", queue)
    print("Ukuran Queue:", queue.size())
    print("Elemen depan:", queue.peek())

    print("Dequeue:", queue.dequeue())
    print("Setelah dequeue:", queue)
    print("Ukuran sekarang:", queue.size())













