import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #don't need to track the full equation a^2 < b^2 iff sqrt(a^2) < sqrt(b^2).
        #in other words its an unecessary operation when comparing distances from any given point
        #we want k closest points to the origin,
        #we can make a min heap of size k such that the root has the smallest of the k points
        #we can compare new distances with teh root of the heap which needs to hold both distance and
        #coordinates such thatwe can retrieve them with ease
        
        #step 1 initialize and fill the heap
        # we want a max heap actually so that the root contains the furthest element
        #from the origin
        if k>len(points):
            return points
        heap = []
        for i in range(k):
            x,y = points[i]
            distance = x**2 + y**2
            heap.append((-distance,[x,y]))
        heapq.heapify(heap)
        for i in range(k,len(points)):
            distance = points[i][0] **2 + points[i][1]**2
            if -heap[0][0] > distance:
                heapq.heapreplace(heap,(-distance,[points[i][0],points[i][1]]))
        
        return [coord for _, coord in heap]