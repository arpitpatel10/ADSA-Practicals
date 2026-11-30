
class MinHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        self._heapify_up(len(self.heap) - 1)

    def _heapify_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self.heap[index] < self.heap[parent]:
                self.heap[index], self.heap[parent] = \
                    self.heap[parent], self.heap[index]
                index = parent
            else:
                break

    def delete_min(self):
        if not self.heap:
            print("Heap is empty")
            return None

        minimum = self.heap[0]
        last = self.heap.pop()

        if self.heap:
            self.heap[0] = last
            self._heapify_down(0)

        return minimum

    def _heapify_down(self, index):
        n = len(self.heap)

        while True:
            smallest = index
            left = 2 * index + 1
            right = 2 * index + 2

            if left < n and self.heap[left] < self.heap[smallest]:
                smallest = left

            if right < n and self.heap[right] < self.heap[smallest]:
                smallest = right

            if smallest != index:
                self.heap[index], self.heap[smallest] = \
                    self.heap[smallest], self.heap[index]
                index = smallest
            else:
                break

    def search(self, value):
        return value in self.heap

    def display(self):
        print("Min Heap:", self.heap)


h = MinHeap()

print("Name: ARPIT VINODCHANDRA PATEL")
print("Roll No.: 26PG030204")

for value in [20, 10, 30, 5, 40, 15]:
    h.insert(value)

h.display()

print("Search 30:", "Found" if h.search(30) else "Not Found")

print("Deleted Minimum:", h.delete_min())

h.display()
