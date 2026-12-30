import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = nums[:k]
        heapq.heapify(self.heap)
        for num in nums[k:]:
            if num > self.heap[0]:
                heapq.heapreplace(self.heap,num)
        #now have a min heap that stores the k largest numbers

    def add(self, val: int) -> int: 
        if len(self.heap) < self.k:
            heapq.heappush(self.heap,val)
        elif self.heap and val > self.heap[0]:
            heapq.heapreplace(self.heap,val)
        return self.heap[0]


        
