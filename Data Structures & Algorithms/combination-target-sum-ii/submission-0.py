class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ans = []
        current = []
        def dfs(i,total):
            if total == target:
                ans.append(current.copy())
                return
            if total >target or i == len(candidates):
                return

            current.append(candidates[i])
            dfs(i+1,total+candidates[i])
            current.pop()
            dup = candidates[i]
            while i<len(candidates) and candidates[i] == dup :
                i+=1
            dfs(i,total)
        candidates.sort()
        dfs(0,0)
        return ans

