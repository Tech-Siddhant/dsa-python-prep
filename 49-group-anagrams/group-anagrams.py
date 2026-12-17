from collections import defaultdict

class Solution:
    def groupAnagrams(self, str: list[str]) -> list[list[str]]:
        groups: defaultdict[tuple(int,...), list(str)] = defaultdict(list)
        
        for s in str:
            count = [0] * 26
            
            for c in s:
                count[ord(c) - ord("a")] += 1
                
            groups[tuple(count)].append(s)
        
        return list(groups.values())
