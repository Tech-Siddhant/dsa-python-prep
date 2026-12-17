class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts: dict[str, int] = {}
        if len(s) != len(t):
            return False
        for char in s:
            counts[char] = counts.get(char, 0) + 1

        for char in t:
            if counts.get(char, 0) == 0:
                return False
            counts[char] = counts.get(char) - 1
        return True
