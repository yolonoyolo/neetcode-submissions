import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #first create a frequency map
        fmap = {}
        for num in nums:
            fmap[num] = fmap.get(num,0) + 1
        items = [(count,num) for num, count in fmap.items()]
        #now we know how many time each number appears, so now its justa matter of finding the top k ones
        
        heap = items[:k]
        heapq.heapify(heap)
        #start our heap with the first k elements and their counts
        #now we check the root of the heap for against every other element if a frequency is greater we can swap it out for the current root
        for count, num in items[k:]:
            if count > heap[0][0]:
                heapq.heapreplace(heap,(count,num))

        return [num for count,num in heap] 