class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hmap = {}
        for char in s:
            if char in hmap:
                hmap[char] += 1
            else:
                hmap[char] = 1
        for char in t:
            if char not in hmap:
                return False
            else:
                hmap[char] -=1
        print(max(hmap,key=lambda x:hmap[x]))
        return True if max(hmap.values()) == 0 else False