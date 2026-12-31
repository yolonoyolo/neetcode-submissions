class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        #on each recursive call put the smallest item to teh left and the and the heaviest on teh right, pass on the rest of the number and yea, append once you've got no option
        ans = []
        def dfs(curr, remain):
            
            
            if len(curr) == len(nums):
                
                ans.append(curr.copy())
                return
            #explore every possible sub decision, so if curr is 1 and remain is 2 and 3 then we wanna explore both 2 and 3
            for i, num in enumerate(remain):
                curr.append(num)
                dfs(curr,remain[:i] +remain[i+1:])
                curr.pop()
        
        dfs([],nums)

        return ans    