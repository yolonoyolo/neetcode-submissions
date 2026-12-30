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
                #reached the end of the sequence so ie 1,2,3 exists we find 1 x=2 now we go until x=3 where the lngth of the sequence is now diff +1 for the length