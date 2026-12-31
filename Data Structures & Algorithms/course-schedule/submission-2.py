from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)

        indegs = [0]*numCourses
        for a,b in prerequisites:
            adj[a].append(b)
            indegs[b]+=1

        if min(indegs) != 0:
            return False
        
        q = deque()
        #append the no prereq courses to the q
        for i in range(numCourses):
            if indegs[i] == 0:
                q.append(i)
            
        while q: 
            for _ in range(len(q)):
                classnum = q.popleft()
                for dependant in adj[classnum]:
                    indegs[dependant] -= 1
                    if indegs[dependant] == 0:
                        q.append(dependant)
                

            #process the starter classes
            #once complete we can deliver the indegs from the indeg list
            #then we add any classes who's indegs dropped to zero to the queue

        return sum(indegs) == 0 #no cycle we're good

