class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        # Maintain a min-heap of size k
        self.heap = nums
        self.k = k
        heapq.heapify(self.heap)

        print(self.heap)

        while len(self.heap) > self.k:
            heapq.heappop(self.heap)

        print(self.heap)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        
        while len(self.heap) > self.k:
            heapq.heappop(self.heap)

        return self.heap[0]



        
