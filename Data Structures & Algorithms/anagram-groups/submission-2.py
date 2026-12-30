class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        maps = {}
        for word in strs:
            temp = "".join(sorted(word))
            if temp not in maps:
                maps[temp] = [word]
            else:
                maps[temp].append(word)

        return list(maps.values())   