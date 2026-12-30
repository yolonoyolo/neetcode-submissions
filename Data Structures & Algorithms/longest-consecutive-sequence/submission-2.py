class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seq = set(nums)
        ans = 0
        for num in seq:
            if num-1 not in seq:
                #start of a sequence
                x = num+1
                while x in seq:
                    x +=1
                ans = max(ans, x-num)
        return ans
              