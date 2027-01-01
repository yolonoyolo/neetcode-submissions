class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        ans = []
        start = 0
        end = 0
        cmap = defaultdict(set)
        for i, char in enumerate(s):
            cmap[char] = i
        

        for i, char in enumerate(s):
            end = max(cmap[char],end)
            if i == end:
                ans.append(end-start+1)
                start = i+1
        return ans
