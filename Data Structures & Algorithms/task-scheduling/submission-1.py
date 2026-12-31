from collections import deque, Counter
import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:   
        count = Counter(tasks)
        heap = [-count for count in count.values()]
        heapq.heapify(heap)
        
        
        ans = 0 #cycles
        q = deque() # cd queue storing count and next timestamp its available [-count,time]
        while q or heap:
            ans+=1
            if not heap:
                time = q[0][1]
            #empty heap non empty queue so jump to the next available timestamp. no need to wait out idle cycles
            else:
                count = 1 + heapq.heappop(heap) #decrement the count on the most frequent process
                if count:
                    q.append([count,ans+n])
            if q and q[0][1] == ans:
                heapq.heappush(heap,q.popleft()[0]) 

        return ans
        
